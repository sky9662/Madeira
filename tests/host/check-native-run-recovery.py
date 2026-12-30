#!/usr/bin/env python3
"""Positive and negative provenance controls for verifier-only native reuse."""
import copy
import importlib.util
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('native_recovery', root / 'tools/validate-native-run.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
repo, sdk = 'sky9662/Madeira', 'a' * 20
run = dict(id=123, head_sha='b' * 40, status='completed', head_branch='feature/controller-editor-enhancements',
           repository=dict(full_name=repo, id=456), head_repository=dict(full_name=repo, id=456))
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

app_run = dict(run, head_branch='feature/controller-editor-panel-placement')
app_artifacts = copy.deepcopy(artifacts)
for i, artifact in enumerate(app_artifacts, 1):
    artifact.update(id=i, digest='sha256:' + 'c' * 64, workflow_run=dict(
        id=run['id'], head_sha=run['head_sha'], repository_id=456, head_repository_id=456))
assert module.validate(app_run, jobs, app_artifacts, repo, sdk, 'app-only') == run['head_sha']
ci_run = dict(run, head_branch='feature/controller-editor-native-reuse')
for mode in ['verifier-only', 'app-only']:
    assert module.validate(ci_run, jobs, app_artifacts, repo, sdk, mode) == run['head_sha']
module.validate_changes(['app/Madeira/ContentView.swift', 'app/Madeira/Controls/NewPanel.swift',
                         'tests/host/check-control-presets.py',
                         'tests/host/check-per-game-touch-mouse.py',
                         'app/Madeira/Localizable.xcstrings'], 'app-only')
reject('UI catalog in verifier-only mode',
       lambda: module.validate_changes(['app/Madeira/Localizable.xcstrings']))
reject('panel donor in legacy mode', lambda: module.validate(app_run, jobs, app_artifacts, repo, sdk))
reject('unknown mode', lambda: module.validate(app_run, jobs, app_artifacts, repo, sdk, 'anything'))
for path in ['FEX', 'wine', 'tools/build/build-llvm-ios.sh', 'tools/build/runtime-components.json',
             'app/Madeira/arm64ec-windows/example.dll', 'app/Madeira/Info.plist',
             'app/Madeira/../../FEX/code.swift', 'build/new.swift',
             'app/Madeira/arbitrary.json',
             'app/Madeira/arm64ec-windows/Inventory.swift', 'app/Madeira/d3d12/Shader.swift']:
    reject('App-only changed native/build input ' + path,
           lambda path=path: module.validate_changes([path], 'app-only'))
for field, value in [('id', 999), ('head_sha', 'd' * 40), ('repository_id', 789), ('head_repository_id', 789)]:
    broken = copy.deepcopy(app_artifacts)
    broken[0]['workflow_run'][field] = value
    reject('App-only artifact origin ' + field,
           lambda: module.validate(app_run, jobs, broken, repo, sdk, 'app-only'))
for field, value in [('digest', ''), ('digest', 'sha256:wrong'), ('id', 0), ('expired', True)]:
    broken = copy.deepcopy(app_artifacts); broken[0][field] = value
    reject('App-only artifact ' + field,
           lambda: module.validate(app_run, jobs, broken, repo, sdk, 'app-only'))
reject('App-only wrong SDK', lambda: module.validate(app_run, jobs, app_artifacts, repo, 'e' * 20, 'app-only'))
broken_jobs = copy.deepcopy(jobs); broken_jobs[1]['conclusion'] = 'failure'
reject('App-only unsuccessful native job', lambda: module.validate(app_run, broken_jobs, app_artifacts, repo, sdk, 'app-only'))
print('PASS: App-only changes retain native provenance, SDK and component success guards')

# A run can finish with no latest jobs after a startup failure. Historical job
# evidence must be explicitly selected and still belong to the exact donor.
historical_run = dict(ci_run, run_attempt=50, conclusion='startup_failure')
historical_jobs = [dict(job, run_id=run['id'], run_attempt=50, head_sha=run['head_sha']) for job in jobs]
assert module.validate_attempt(historical_run, 50, historical_run, historical_jobs) == historical_jobs
assert module.validate(historical_run, historical_jobs, app_artifacts, repo, sdk, 'app-only') == run['head_sha']
for attempt in [0, -1, 51, True, '50']:
    reject('invalid historical attempt ' + str(attempt),
           lambda attempt=attempt: module.validate_attempt(historical_run, attempt, historical_run, historical_jobs))
for key, value in [('id', 999), ('head_sha', 'd' * 40), ('head_branch', 'other'),
                   ('run_attempt', 49), ('status', 'in_progress'),
                   ('repository', dict(id=999, full_name=repo)),
                   ('head_repository', dict(id=456, full_name='other/Madeira'))]:
    reject('historical attempt ' + key, lambda key=key, value=value: module.validate_attempt(
        historical_run, 50, dict(historical_run, **{key: value}), historical_jobs))
reject('empty historical jobs', lambda: module.validate_attempt(historical_run, 50, historical_run, []))
for key, value in [('run_id', 999), ('run_attempt', 49), ('head_sha', 'd' * 40)]:
    broken = copy.deepcopy(historical_jobs); broken[0][key] = value
    reject('historical job ' + key, lambda: module.validate_attempt(historical_run, 50, historical_run, broken))
broken = copy.deepcopy(historical_jobs); broken[0]['conclusion'] = 'failure'
reject('historical unsuccessful component', lambda: module.validate(historical_run, broken, app_artifacts, repo, sdk, 'app-only'))
reject('latest empty jobs are not silently accepted', lambda: module.validate(historical_run, [], app_artifacts, repo, sdk, 'app-only'))
print('PASS: explicit historical attempt retains immutable native job/source checks')

original_contract = module.NATIVE_CONTRACT
module.NATIVE_CONTRACT = {'fixture': {'inputs': ['app/Madeira/ContentView.swift',
    'tests/host/check-control-presets.py', 'app/Madeira/Localizable.xcstrings']}}
for path in module.NATIVE_CONTRACT['fixture']['inputs']:
    reject('native contract takes precedence over App/test allowlist ' + path,
           lambda path=path: module.validate_changes([path], 'app-only'))
module.NATIVE_CONTRACT = original_contract

workflow = (root / '.github/workflows/build.yml').read_text()
recovery = (root / '.github/workflows/controller-app-recovery.yml').read_text()
assert "if: inputs.native_run_id == ''" in workflow
assert "if: github.event_name == 'workflow_dispatch' && inputs.native_run_id != ''" in workflow
assert 'uses: ./.github/workflows/controller-app-recovery.yml' in workflow
assert 'actions: read' in recovery
assert "native_run_attempt: ${{ inputs.native_run_attempt || '' }}" in workflow
assert 'DONOR_ATTEMPT: ${{ inputs.native_run_attempt }}' in recovery and '--attempt "$DONOR_ATTEMPT"' in recovery
assert recovery.count('run-id: ${{ inputs.native_run_id }}') == 4
assert 'continue-on-error' not in recovery, 'donor downloads and verification are mandatory'
assert recovery.index('python3 tools/validate-native-run.py') < recovery.index('name: Recover verified LLVM')
assert recovery.index('name: Verify actual controller editor IPA') < recovery.index('name: Madeira-ipa')
assert "if: failure() && hashFiles('dist/Madeira.ipa') != ''" in recovery
assert 'name: diagnostic-unverified-ipa' in recovery and 'retention-days: 30' in recovery
for component in ['cache-gnutls', 'cache-ffmpeg', 'cache-freetype', 'cache-rppairing', 'cache-xodus']:
    assert 'id: ' + component in recovery
print('PASS: single-job recovery retains strict downloads, native provenance and normal IPA gates')

assert 'options: [verifier-only, app-only]' in workflow
assert "native_reuse_mode: ${{ inputs.native_reuse_mode || 'verifier-only' }}" in workflow
assert 'Full App-only preflight' in recovery
normal_plan = workflow.split('  plan:', 1)[1].split('\n  reuse:', 1)[0]
for script in set(re.findall(r'python3 (tests/host/[\w.-]+\.py)', normal_plan)):
    assert 'python3 ' + script in recovery, 'App-only preflight omitted ' + script
assert 'madeira-d3d12/tests/native/dxil_cache_test.c' in recovery
assert 'bash build/madeira-d3d12/deps.sh' in recovery
assert recovery.index('python3 tools/restore-native-artifacts.py') < recovery.index('name: Build current App')
assert 'retention-days: 1\n' not in workflow, 'native donor retention must support future reuse'
print('PASS: App-only path retains every normal preflight and actual current-source IPA gate')
