#!/usr/bin/env python3
"""Accept an immutable same-repository donor only for a verifier-only IPA repair."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import urllib.request

COMPONENTS = ['dock', 'windows', 'moltenvk', 'zink', 'mesa-d3d12', 'vulkan-pe', 'kosmickrisp']
REPAIR_PATHS = {
    'tools/verify-controller-editor-ipa.py', 'tools/validate-native-run.py',
    'tests/host/check-controller-editor-ipa.py', 'tests/host/check-native-run-recovery.py',
    '.github/workflows/build.yml', '.github/workflows/controller-app-recovery.yml',
    'docs/local-build/CI-LESSONS.md', 'docs/local-build/IPA-BUILD-RUNBOOK.md', 'AGENTS.md',
}


def validate(run, jobs, artifacts, repository, sdk):
    source = run.get('head_sha', '')
    if not re.fullmatch('[0-9a-f]{40}', source) or run.get('status') != 'completed':
        raise ValueError('donor must be a completed run with an immutable source SHA')
    if run.get('repository', {}).get('full_name') != repository or run.get('head_repository', {}).get('full_name') != repository:
        raise ValueError('donor must belong to this repository, including its head')
    if run.get('head_branch') != 'feature/controller-editor-enhancements':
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
    return source


def validate_changes(paths):
    unexpected = set(paths) - REPAIR_PATHS
    if unexpected:
        raise ValueError('verifier-only recovery refuses changed build/app/native inputs: ' + ', '.join(sorted(unexpected)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run_id')
    parser.add_argument('sdk')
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
    source = validate(run, get(base + '/jobs?filter=latest&per_page=100')['jobs'],
                      get(base + '/artifacts?per_page=100')['artifacts'], repository, args.sdk)
    root = Path(__file__).resolve().parents[1]
    subprocess.run(['git', 'fetch', '--no-tags', '--depth=1', 'origin', source], cwd=root, check=True)
    changed = subprocess.check_output(['git', 'diff', '--name-only', source, 'HEAD'], cwd=root, text=True).splitlines()
    validate_changes(changed)
    with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
        output.write('run=' + args.run_id + '\nsource=' + source + '\n')
    print('Verified same-source native inputs and successful donor components:', args.run_id, source, args.sdk)


if __name__ == '__main__':
    main()
