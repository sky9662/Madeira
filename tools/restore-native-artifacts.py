#!/usr/bin/env python3
"""Restore only the donor artifacts selected by validate-native-run.py."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import tempfile
import urllib.error
import urllib.request
import zipfile


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        return None


def restore(archive_path, artifact, root, sdk):
    name = artifact['name']
    destinations = {f'native-{n}-{sdk}': p for n, p in (
        ('llvm', 'toolchains'), ('fex', 'FEX/build-ios'), ('i386', 'app/Madeira/i386-windows'))}
    components = {'dock', 'windows', 'moltenvk', 'zink', 'mesa-d3d12', 'vulkan-pe', 'kosmickrisp'}
    if name.startswith('runtime-') and name[8:] in components:
        destination = root / '.runtime-cache'
        prefix = name[8:] + '/'
    elif name in destinations:
        destination = root / destinations[name]
        prefix = None
    else:
        raise ValueError('unexpected native artifact name')
    with archive_path.open('rb') as stream:
        actual = 'sha256:' + hashlib.file_digest(stream, 'sha256').hexdigest()
    if actual != artifact['digest']:
        raise ValueError('native artifact archive digest mismatch')
    destination = destination.resolve()
    if not destination.is_relative_to(root.resolve()):
        raise ValueError('native destination escapes checkout')
    with zipfile.ZipFile(archive_path) as archive:
        if archive.testzip() is not None:
            raise ValueError('native artifact CRC mismatch')
        seen = set()
        entries = []
        for entry in archive.infolist():
            member = entry.orig_filename
            path = PurePosixPath(member)
            if (not member or path.is_absolute() or '..' in path.parts
                    or chr(92) in member or ':' in member
                    or member.rstrip('/') != path.as_posix()
                    or stat.S_ISLNK(entry.external_attr >> 16) or member in seen
                    or (prefix and not member.startswith(prefix))):
                raise ValueError('unsafe or duplicate native artifact path')
            target = (destination / path.as_posix()).resolve()
            if not target.is_relative_to(destination):
                raise ValueError('native artifact follows an escaping symlink')
            seen.add(member)
            entries.append((entry, target))
        # Validate every entry before writing any of this archive.
        for entry, target in entries:
            if entry.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(entry) as source, target.open('wb') as output:
                    shutil.copyfileobj(source, output)
    print('Restored digest/CRC-verified native artifact:', name)


def download(repository, artifact, destination):
    request = urllib.request.Request(
        f'https://api.github.com/repos/{repository}/actions/artifacts/{artifact["id"]}/zip',
        headers={'Authorization': 'Bearer ' + os.environ['GH_TOKEN'],
                 'Accept': 'application/vnd.github+json'})
    try:
        urllib.request.build_opener(NoRedirect()).open(request, timeout=60)
    except urllib.error.HTTPError as response:
        if response.code != 302:
            raise ValueError(f'native artifact API returned HTTP {response.code}') from None
        location = response.headers['Location']
    else:
        raise ValueError('expected native artifact download redirect')
    if not location.startswith('https://'):
        raise ValueError('native artifact redirect must use HTTPS')
    # Do not forward the GitHub token to the signed storage URL.
    with urllib.request.urlopen(location, timeout=60) as source, destination.open('wb') as output:
        shutil.copyfileobj(source, output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text())
    repository = os.environ['GITHUB_REPOSITORY']
    if (manifest['repository'] != repository
            or not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repository)
            or not re.fullmatch('[0-9a-f]{20}', manifest['sdk'])):
        raise ValueError('native manifest repository/SDK mismatch')
    root = Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory() as tmp:
        for artifact in manifest['artifacts']:
            archive = Path(tmp) / 'native.zip'
            download(repository, artifact, archive)
            restore(archive, artifact, root, manifest['sdk'])


if __name__ == '__main__':
    main()
