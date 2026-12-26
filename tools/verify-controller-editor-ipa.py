#!/usr/bin/env python3
"""Verify this fork's editor IPA and report the bytes actually packaged."""
import argparse
import hashlib
import json
from pathlib import Path
import plistlib
import re
import struct
import zipfile


def macho(data, file_type):
    """Validate an arm64 Mach-O header and return its direct dylib dependencies."""
    if len(data) < 32:
        raise ValueError('truncated Mach-O header')
    magic, cpu, _, kind, count, size, _, _ = struct.unpack_from('<8I', data)
    if magic != 0xfeedfacf or cpu != 0x0100000c or kind != file_type:
        raise ValueError('unexpected Mach-O architecture or file type')
    end = 32 + size
    if end > len(data) or count > size // 8:
        raise ValueError('invalid Mach-O load command table')
    offset, dependencies = 32, []
    for _ in range(count):
        if offset + 8 > end:
            raise ValueError('truncated Mach-O load command')
        command, length = struct.unpack_from('<2I', data, offset)
        if length < 8 or length % 8 or offset + length > end:
            raise ValueError('invalid Mach-O load command size')
        if command in (0xc, 0x80000018, 0x8000001f):  # load, weak load, re-export
            if length < 24:
                raise ValueError('truncated dylib load command')
            name_offset = struct.unpack_from('<I', data, offset + 8)[0]
            if not 24 <= name_offset < length:
                raise ValueError('invalid dylib name offset')
            name = data[offset + name_offset:offset + length]
            if b'\0' not in name:
                raise ValueError('unterminated dylib name')
            dependencies.append(name.split(b'\0', 1)[0].decode('utf-8'))
        offset += length
    if offset != end:
        raise ValueError('Mach-O load command size mismatch')
    return dependencies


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
        dependencies = macho(binary, 2)  # MH_EXECUTE
        code_path = executable
        if b'TouchControlEditState' not in binary:
            # Xcode's Debug executable is a loader; the app code is in this
            # directly linked dylib. An unrelated bundled file is not evidence.
            debug = executable + '.debug.dylib'
            paths = [base + debug for base in ('@rpath/', '@loader_path/', '@executable_path/')]
            if not any(name in dependencies for name in paths):
                raise ValueError('compiled controller editor is missing from application')
            binary = archive.read(prefix + debug)
            macho(binary, 6)  # MH_DYLIB
            if b'TouchControlEditState' not in binary:
                raise ValueError('compiled controller editor is missing from loaded debug dylib')
            code_path = debug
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
            'editor_code': code_path,
            'sha256': digest,
            'bytes': Path(path).stat().st_size}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ipa', type=Path)
    parser.add_argument('--source', required=True)
    parser.add_argument('--bundle-id', default='com.willfaust.madeora')
    parser.add_argument('--version', default='0.3.13')
    args = parser.parse_args()
    print(json.dumps(verify(args.ipa, args.source, args.bundle_id, args.version), indent=2))
