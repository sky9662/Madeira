#!/usr/bin/env python3
"""Verify this fork's editor IPA and report the bytes actually packaged."""
import argparse
import hashlib
import json
from pathlib import Path
import plistlib
import re
import zipfile


def verify(path, source, bundle_id, version):
    if not re.fullmatch(r'[0-9a-f]{40}', source):
        raise ValueError('expected source must be a full Git SHA')
    with zipfile.ZipFile(path) as archive:
        bad = archive.testzip()
        if bad:
            raise ValueError('ZIP CRC failure: ' + bad)
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise ValueError('duplicate ZIP paths')
        infos = [n for n in names if re.fullmatch(r'Payload/[^/]+\.app/Info.plist', n)]
        if len(infos) != 1:
            raise ValueError('expected exactly one application payload')
        prefix = infos[0].removesuffix('Info.plist')
        info = plistlib.loads(archive.read(infos[0]))
        for key, expected in [('CFBundleIdentifier', bundle_id), ('CFBundleShortVersionString', version),
                              ('MadeiraCommit', source), ('MadeiraControllerEditor', 1)]:
            if info.get(key) != expected:
                raise ValueError(f'{key}: expected {expected!r}, got {info.get(key)!r}')
        executable = info.get('CFBundleExecutable')
        if not isinstance(executable, str) or '/' in executable or executable in ('', '.', '..'):
            raise ValueError('invalid executable name')
        binary = archive.read(prefix + executable)
        if binary[:8] != bytes.fromhex('cffaedfe0c000001'):
            raise ValueError('expected an arm64 Mach-O application')
        if b'TouchControlEditState' not in binary:
            raise ValueError('compiled controller editor is missing from application')
        for required in ['prefix-template.tar.gz', 'arm64ec-windows/xtajit64.dll',
                         'x86_64-vcruntime/vcruntime140.dll', 'legal/THIRD-PARTY-NOTICES.md']:
            if not archive.read(prefix + required):
                raise ValueError('empty packaged resource: ' + required)
        notices = archive.read(prefix + 'legal/THIRD-PARTY-NOTICES.md')
        if b'Includes work from BCD by thebcd69' not in notices:
            raise ValueError('BCD attribution missing from bundled notices')
    with open(path, 'rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    return {'ipa': str(path), 'source': source, 'bundle_id': bundle_id, 'version': version,
            'sha256': digest,
            'bytes': Path(path).stat().st_size}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ipa', type=Path)
    parser.add_argument('--source', required=True)
    parser.add_argument('--bundle-id', default='com.willfaust.madeora')
    parser.add_argument('--version', default='0.3.6')
    args = parser.parse_args()
    print(json.dumps(verify(args.ipa, args.source, args.bundle_id, args.version), indent=2))
