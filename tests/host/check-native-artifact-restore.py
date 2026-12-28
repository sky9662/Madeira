#!/usr/bin/env python3
"""Exercise actual archive integrity and extraction boundaries before native reuse."""
import hashlib
import importlib.util
from pathlib import Path
import stat
import tempfile
import warnings
import zipfile

root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('native_restore', root / 'tools/restore-native-artifacts.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
sdk = 'a' * 20


def fixture(path, entries):
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', UserWarning)
        with zipfile.ZipFile(path, 'w') as archive:
            for name, data, symlink in entries:
                info = zipfile.ZipInfo(name)
                info.filename = name  # Preserve deliberately malformed ZIP names on Windows.
                info.external_attr = ((stat.S_IFLNK if symlink else stat.S_IFREG) | 0o644) << 16
                archive.writestr(info, data)
    return 'sha256:' + hashlib.sha256(path.read_bytes()).hexdigest()


with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    archive = tmp / 'native.zip'
    checkout = tmp / 'checkout'; checkout.mkdir()
    digest = fixture(archive, [('dock/manifest.json', b'{}', False), ('dock/files/example.dll', b'PE fixture', False)])
    module.restore(archive, dict(name='runtime-dock', digest=digest), checkout, sdk)
    assert (checkout / '.runtime-cache/dock/files/example.dll').read_bytes() == b'PE fixture'
    for component, entry, dest in [
        ('llvm', 'llvm-ios-build/lib/libLLVMCore.a', 'toolchains/llvm-ios-build/lib/libLLVMCore.a'),
        ('fex', 'FEXCore/Source/libFEXCore.a', 'FEX/build-ios/FEXCore/Source/libFEXCore.a'),
        ('i386', 'ntdll.dll', 'app/Madeira/i386-windows/ntdll.dll')]:
        digest = fixture(archive, [(entry, b'archive fixture', False)])
        module.restore(archive, dict(name=f'native-{component}-{sdk}', digest=digest), checkout, sdk)
        assert (checkout / dest).read_bytes() == b'archive fixture'

    def reject(label, entries, bad_digest=False):
        digest = fixture(archive, entries)
        target = tmp / 'reject'; target.mkdir(exist_ok=True)
        try:
            module.restore(archive, dict(name='runtime-dock', digest='sha256:' + '0'*64 if bad_digest else digest), target, sdk)
        except (ValueError, zipfile.BadZipFile):
            assert not list(target.rglob('*')), 'invalid archive wrote before full validation'
            print('PASS: reject ' + label)
        else:
            raise AssertionError('accepted ' + label)

    reject('digest mismatch', [('dock/file', b'data', False)], bad_digest=True)
    for name in ['../outside', '/absolute', 'dock/../../outside', 'dock\\outside', 'C:/outside', 'other/file']:
        reject('unsafe member ' + name, [('dock/good', b'ok', False), (name, b'bad', False)])
    reject('duplicate member', [('dock/file', b'one', False), ('dock/file', b'two', False)])
    reject('symlink member', [('dock/link', b'../outside', True)])
    digest = fixture(archive, [('dock/file', b'CRC fixture', False)])
    raw = archive.read_bytes().replace(b'CRC fixture', b'CRC fixturX', 1)
    archive.write_bytes(raw)
    digest = 'sha256:' + hashlib.sha256(raw).hexdigest()
    try:
        module.restore(archive, dict(name='runtime-dock', digest=digest), tmp / 'crc-target', sdk)
    except (ValueError, zipfile.BadZipFile):
        print('PASS: reject CRC corruption even with matching archive digest')
    else:
        raise AssertionError('accepted CRC corruption')
print('PASS: native archives retain digest, CRC and safe extraction boundaries')
