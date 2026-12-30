#!/usr/bin/env python3
"""Validate immutable native artifacts before verifier repair or an App-only build."""
import argparse
import fnmatch
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import urllib.request

COMPONENTS = ['dock', 'windows', 'moltenvk', 'zink', 'mesa-d3d12', 'vulkan-pe', 'kosmickrisp']
REPAIR_PATHS = {
    'tools/verify-controller-editor-ipa.py', 'tools/validate-native-run.py',
    'tests/host/check-controller-editor-ipa.py', 'tests/host/check-native-run-recovery.py',
    '.github/workflows/build.yml', '.github/workflows/controller-app-recovery.yml',
    'docs/local-build/CI-LESSONS.md', 'docs/local-build/IPA-BUILD-RUNBOOK.md', 'AGENTS.md',
    'docs/local-build/TOUCH-MOUSE-TOGGLE.md',
}
APP_TEST_PATHS = {
    'tests/host/check-control-presets.py', 'tests/host/check-controller-editor.py',
    'tests/host/check-hunt-game-fingers.py', 'tests/host/check-native-artifact-restore.py',
    'tests/host/check-build-inputs.py',
    'tests/host/check-per-game-touch-mouse.py',
    'tools/restore-native-artifacts.py',
}
MODES = ('verifier-only', 'app-only')
# This existing bundled UI catalog is App-only; do not permit arbitrary resources.
APP_RESOURCE_PATHS = {'app/Madeira/Localizable.xcstrings'}
NATIVE_CONTRACT = json.loads((Path(__file__).resolve().parent / 'build/runtime-components.json').read_text())


def validate_attempt(run, attempt, selected, jobs):
    """Explicit historical job evidence, tied to the same immutable run/source."""
    if type(attempt) is not int or not 1 <= attempt <= run.get('run_attempt', 0):
        raise ValueError('invalid donor attempt')
    if selected.get('status') != 'completed' or selected.get('run_attempt') != attempt:
        raise ValueError('donor attempt is not completed')
    for key in ('id', 'head_sha', 'head_branch'):
        if selected.get(key) != run.get(key):
            raise ValueError('donor attempt identity mismatch: ' + key)
    for key in ('repository', 'head_repository'):
        expected = run.get(key, {})
        actual = selected.get(key, {})
        if not expected.get('id') or any(actual.get(field) != expected.get(field) for field in ('id', 'full_name')):
            raise ValueError('donor attempt repository mismatch')
    if not jobs or any(job.get('run_id') != run['id'] or job.get('run_attempt') != attempt
                       or job.get('head_sha') != run['head_sha'] for job in jobs):
        raise ValueError('donor attempt job provenance mismatch')
    return jobs


def validate(run, jobs, artifacts, repository, sdk, mode='verifier-only'):
    if mode not in MODES:
        raise ValueError('unknown native reuse mode')
    source = run.get('head_sha', '')
    if not re.fullmatch('[0-9a-f]{40}', source) or run.get('status') != 'completed':
        raise ValueError('donor must be a completed run with an immutable source SHA')
    if run.get('repository', {}).get('full_name') != repository or run.get('head_repository', {}).get('full_name') != repository:
        raise ValueError('donor must belong to this repository, including its head')
    branches = {'feature/controller-editor-enhancements', 'feature/controller-editor-native-reuse'}
    if mode == 'app-only':
        branches.add('feature/controller-editor-panel-placement')
    if run.get('head_branch') not in branches:
        raise ValueError('unexpected donor branch')
    expected_jobs = ['plan', 'llvm', 'fex', 'i386'] + ['runtime (' + name + ')' for name in COMPONENTS]
    for name in expected_jobs:
        matching = [job for job in jobs if job.get('name') == name]
        if len(matching) != 1 or matching[0].get('conclusion') != 'success':
            raise ValueError('donor component did not succeed: ' + name)
    expected = ['native-' + name + '-' + sdk for name in ['llvm', 'fex', 'i386']]
    expected += ['runtime-' + name for name in COMPONENTS]
    for name in expected:
        matching = [artifact for artifact in artifacts if artifact.get('name') == name]
        if len(matching) != 1 or matching[0].get('expired') or matching[0].get('size_in_bytes', 0) <= 0:
            raise ValueError('missing, expired or wrong-SDK donor artifact: ' + name)
        if mode == 'app-only':
            artifact = matching[0]
            origin = artifact.get('workflow_run', {})
            if (not isinstance(artifact.get('id'), int) or artifact['id'] <= 0
                    or not re.fullmatch(r'sha256:[0-9a-f]{64}', artifact.get('digest', ''))
                    or not run.get('id') or origin.get('id') != run['id']
                    or origin.get('head_sha') != source
                    or origin.get('repository_id') != run.get('repository', {}).get('id')
                    or origin.get('head_repository_id') != run.get('head_repository', {}).get('id')):
                raise ValueError('unverified native artifact provenance/digest: ' + name)
    return source


def validate_changes(paths, mode='verifier-only'):
    if mode not in MODES:
        raise ValueError('unknown native reuse mode')
    def allowed(path):
        parts = PurePosixPath(path).parts
        native_patterns = [pattern for spec in NATIVE_CONTRACT.values() for pattern in spec['inputs']]
        native_dirs = {'arm64ec-windows', 'aarch64-windows', 'i386-windows',
                       'x86_64-opengl', 'vulkan', 'd3d12', 'compat'}
        native_input = (any(fnmatch.fnmatchcase(path, pattern) for pattern in native_patterns)
                        or (len(parts) >= 3 and parts[:2] == ('app', 'Madeira') and parts[2] in native_dirs))
        if mode == 'app-only' and native_input:
            return False
        if path in REPAIR_PATHS:
            return True
        if mode != 'app-only':
            return False
        app_swift = (len(parts) >= 3 and parts[:2] == ('app', 'Madeira')
                     and '..' not in parts and path.endswith('.swift'))
        return path in APP_TEST_PATHS or path in APP_RESOURCE_PATHS or app_swift
    unexpected = {path for path in paths if not allowed(path)}
    if unexpected:
        raise ValueError(mode + ' reuse refuses changed inputs: ' + ', '.join(sorted(unexpected)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run_id')
    parser.add_argument('sdk')
    parser.add_argument('--mode', choices=MODES, default='verifier-only')
    parser.add_argument('--manifest', type=Path)
    parser.add_argument('--attempt', type=int, help='Explicit completed donor attempt; no automatic fallback')
    args = parser.parse_args()
    if not re.fullmatch('[0-9]+', args.run_id) or not re.fullmatch('[0-9a-f]{20}', args.sdk):
        raise ValueError('invalid donor run ID or SDK fingerprint')
    repository = os.environ['GITHUB_REPOSITORY']
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repository):
        raise ValueError('invalid repository')
    def get(path):
        request = urllib.request.Request('https://api.github.com/repos/' + repository + path,
            headers={'Authorization': 'Bearer ' + os.environ['GH_TOKEN'], 'Accept': 'application/vnd.github+json'})
        with urllib.request.urlopen(request) as response:
            return json.load(response)
    base = '/actions/runs/' + args.run_id
    run = get(base)
    artifacts = get(base + '/artifacts?per_page=100')['artifacts']
    if args.attempt is None:
        jobs = get(base + '/jobs?filter=latest&per_page=100')['jobs']
    else:
        attempt_base = base + '/attempts/' + str(args.attempt)
        jobs = validate_attempt(run, args.attempt, get(attempt_base),
                                get(attempt_base + '/jobs?per_page=100')['jobs'])
    source = validate(run, jobs, artifacts, repository, args.sdk, args.mode)
    root = Path(__file__).resolve().parents[1]
    subprocess.run(['git', 'fetch', '--no-tags', '--depth=1', 'origin', source], cwd=root, check=True)
    changed = subprocess.check_output(['git', 'diff', '--name-only', source, 'HEAD'], cwd=root, text=True).splitlines()
    validate_changes(changed, args.mode)
    if args.manifest and args.mode == 'app-only':
        expected = {f'native-{name}-{args.sdk}' for name in ('llvm', 'fex', 'i386')}
        expected.update('runtime-' + name for name in COMPONENTS)
        selected = [{k: artifact[k] for k in ('id', 'name', 'digest')}
                    for artifact in artifacts if artifact['name'] in expected]
        args.manifest.write_text(json.dumps({'repository': repository, 'run': int(args.run_id),
            'source': source, 'sdk': args.sdk, 'attempt': args.attempt, 'artifacts': selected}, indent=2) + '\n')
    with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
        output.write('run=' + args.run_id + '\nsource=' + source + '\n')
    print('Verified unchanged native inputs and successful donor components:', args.mode, args.run_id, source, args.sdk)


if __name__ == '__main__':
    main()
