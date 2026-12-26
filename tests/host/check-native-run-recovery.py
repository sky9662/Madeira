#!/usr/bin/env python3
"""Positive and negative provenance controls for verifier-only native reuse."""
import copy
import importlib.util
from pathlib import Path

root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('native_recovery', root / 'tools/validate-native-run.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
repo, sdk = 'sky9662/Madeira', 'a' * 20
run = dict(head_sha='b' * 40, status='completed', head_branch='feature/controller-editor-enhancements',
           repository=dict(full_name=repo), head_repository=dict(full_name=repo))
jobs = [dict(name=name, conclusion='success') for name in
        ['plan', 'llvm', 'fex', 'i386'] + ['runtime (' + name + ')' for name in module.COMPONENTS]]
artifacts = [dict(name=name, expired=False, size_in_bytes=1) for name in
             ['native-' + name + '-' + sdk for name in ['llvm', 'fex', 'i386']]
             + ['runtime-' + name for name in module.COMPONENTS]]
assert module.validate(run, jobs, artifacts, repo, sdk) == run['head_sha']
module.validate_changes(['tools/verify-controller-editor-ipa.py', '.github/workflows/controller-app-recovery.yml'])
def reject(label, callback):
    try:
        callback()
    except ValueError:
        print('PASS: reject ' + label)
    else:
        raise AssertionError('accepted invalid ' + label)
for key, value in [('head_sha', 'main'), ('status', 'in_progress'), ('head_branch', 'other'),
                   ('repository', dict(full_name='other/Madeira')), ('head_repository', dict(full_name='other/Madeira'))]:
    reject(key, lambda key=key, value=value: module.validate(dict(run, **{key: value}), jobs, artifacts, repo, sdk))
for name in [job['name'] for job in jobs]:
    broken = copy.deepcopy(jobs)
    next(job for job in broken if job['name'] == name)['conclusion'] = 'failure'
    reject('unsuccessful ' + name, lambda: module.validate(run, broken, artifacts, repo, sdk))
for key, value in [('expired', True), ('size_in_bytes', 0), ('name', 'native-llvm-wrong-sdk')]:
    broken = copy.deepcopy(artifacts); broken[0][key] = value
    reject('artifact ' + key, lambda: module.validate(run, jobs, broken, repo, sdk))
reject('missing artifact', lambda: module.validate(run, jobs, artifacts[1:], repo, sdk))
reject('duplicate artifact', lambda: module.validate(run, jobs, artifacts + [artifacts[0]], repo, sdk))
for path in ['FEX', 'wine', 'app/Madeira/ContentView.swift', 'build/ntdll-unix/build.sh', 'tools/build/build-llvm-ios.sh']:
    reject('changed ' + path, lambda path=path: module.validate_changes([path]))
print('PASS: successful native donor and verifier-only change controls')

workflow = (root / '.github/workflows/build.yml').read_text()
recovery = (root / '.github/workflows/controller-app-recovery.yml').read_text()
assert "if: inputs.native_run_id == ''" in workflow
assert "if: github.event_name == 'workflow_dispatch' && inputs.native_run_id != ''" in workflow
assert 'uses: ./.github/workflows/controller-app-recovery.yml' in workflow
assert 'actions: read' in recovery
assert recovery.count('run-id: ${{ inputs.native_run_id }}') == 4
assert 'continue-on-error' not in recovery, 'donor downloads and verification are mandatory'
assert recovery.index('python3 tools/validate-native-run.py') < recovery.index('name: Recover verified LLVM')
assert recovery.index('name: Verify actual controller editor IPA') < recovery.index('name: Madeira-ipa')
assert "if: failure() && hashFiles('dist/Madeira.ipa') != ''" in recovery
assert 'name: diagnostic-unverified-ipa' in recovery and 'retention-days: 30' in recovery
for component in ['cache-gnutls', 'cache-ffmpeg', 'cache-freetype', 'cache-rppairing', 'cache-xodus']:
    assert 'id: ' + component in recovery
print('PASS: single-job recovery retains strict downloads, native provenance and normal IPA gates')
