#!/usr/bin/env python3
"""Positive and negative controls for the actual IPA verifier; these are fixtures,
not evidence of an iOS build. The build runs the same verifier on the real IPA.
"""
import importlib.util
from pathlib import Path
import plistlib
import tempfile
import zipfile

root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('ipa_verifier', root / 'tools/verify-controller-editor-ipa.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
source = 'a' * 40
identity, version = 'com.willfaust.madeora', '0.3.6'
prefix = 'Payload/Madeira.app/'
info = dict(CFBundleIdentifier=identity, CFBundleShortVersionString=version,
            CFBundleExecutable='Madeira', MadeiraCommit=source, MadeiraControllerEditor=1)
files = {'Info.plist': plistlib.dumps(info),
         'Madeira': bytes.fromhex('cffaedfe0c000001') + b'TouchControlEditState',
         'prefix-template.tar.gz': b'prefix fixture', 'arm64ec-windows/xtajit64.dll': b'DLL fixture',
         'x86_64-vcruntime/vcruntime140.dll': b'DLL fixture',
         'legal/THIRD-PARTY-NOTICES.md': b'Includes work from BCD by thebcd69'}
with tempfile.TemporaryDirectory(prefix='madeira-ipa-check-') as tmp:
    path = Path(tmp) / 'fixture.ipa'
    def write(payload):
        with zipfile.ZipFile(path, 'w') as archive:
            for name, data in payload.items():
                archive.writestr(prefix + name, data)
    def verify():
        return module.verify(path, source, identity, version)
    def rejected(label):
        try:
            verify()
        except (ValueError, KeyError, zipfile.BadZipFile):
            print('PASS: reject ' + label)
        else:
            raise AssertionError('accepted invalid ' + label)
    write(files)
    result = verify()
    assert result['source'] == source and len(result['sha256']) == 64
    print('PASS: valid IPA fixture and SHA256')
    for key, value in [('MadeiraCommit', 'b' * 40), ('CFBundleIdentifier', 'com.other.app'),
                       ('CFBundleShortVersionString', '0.1.712'), ('MadeiraControllerEditor', 0)]:
        write(dict(files, **{'Info.plist': plistlib.dumps(dict(info, **{key: value}))}))
        rejected(key)
    for name in files:
        write({key: value for key, value in files.items() if key != name})
        rejected('missing ' + name)
    write(dict(files, Madeira=bytes.fromhex('cffaedfe0c000001') + b'old app'))
    rejected('editor absent from binary')
    write(dict(files, Madeira=b'not arm64 TouchControlEditState'))
    rejected('wrong executable architecture')
    write(files)
    data = path.read_bytes().replace(b'prefix fixture', b'broken fixture', 1)
    path.write_bytes(data)
    rejected('ZIP CRC corruption')

workflow = (root / '.github/workflows/build.yml').read_text()
assert 'feature/controller-editor-enhancements' in workflow
assert workflow.count('python3 tools/verify-controller-editor-ipa.py dist/Madeira.ipa --source "$(git rev-parse HEAD)"') == 2
assert workflow.count('retention-days: 30') == 2
assert 'cancel-in-progress: false' in workflow
assert "GIT_CONFIG_COUNT: ${{ vars.MADEIRA_RPMALLOC_MIRROR || '1' }}" in workflow
pack = (root / 'tools/build/package-ipa.sh').read_text()
assert pack.index("info['MadeiraCommit'] = source") < pack.index('codesign --force --sign -')
assert 'python3 "$ROOT/tools/verify-controller-editor-ipa.py"' in pack
assert workflow.index('python3 tests/host/check-controller-editor.py') < workflow.index('  llvm:')
print('PASS: preflight, provenance-before-signing and artifact verification/retention wiring')
