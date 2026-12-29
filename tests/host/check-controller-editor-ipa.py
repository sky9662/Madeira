#!/usr/bin/env python3
"""Positive and negative controls for the actual IPA verifier; these are fixtures,
not evidence of an iOS build. The build runs the same verifier on the real IPA.
"""
import importlib.util
from pathlib import Path
import plistlib
import re
import struct
import tempfile
import zipfile

root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('ipa_verifier', root / 'tools/verify-controller-editor-ipa.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
source = 'a' * 40
identity, version = 'com.willfaust.madeora', '0.3.30'
project = (root / 'app/Madeira.xcodeproj/project.pbxproj').read_text()
def check_app_versions(text):
    # Extensions have their own versions. Bind the IPA verifier to the main App's
    # Debug and Release configurations, not every target in the project.
    configurations = re.findall(
        r'(?ms)^\t\t[A-F0-9]+ /\* (Debug|Release) \*/ = \{\n'
        r'\t\t\tisa = XCBuildConfiguration;\n(.*?)^\t\t\};', text)
    app = [(name, settings) for name, settings in configurations
           if 'INFOPLIST_FILE = Madeira/Info.plist;' in settings]
    assert len(app) == 2 and {name for name, _ in app} == {'Debug', 'Release'}
    for _, settings in app:
        assert re.findall(r'MARKETING_VERSION = ([^;]+);', settings) == [version]

check_app_versions(project)
for broken in [project.replace(f'MARKETING_VERSION = {version};', 'MARKETING_VERSION = 0.0;', 1),
               project.replace('INFOPLIST_FILE = Madeira/Info.plist;', 'INFOPLIST_FILE = Wrong/Info.plist;', 1)]:
    try:
        check_app_versions(broken)
    except AssertionError:
        pass
    else:
        raise AssertionError('accepted wrong/missing main App version configuration')
print('PASS: main App versions are strict while independent extension versions are allowed')
assert f"parser.add_argument('--version', default='{version}')" in (root / 'tools/verify-controller-editor-ipa.py').read_text()
prefix = 'Payload/Madeira.app/'
def macho(kind=2, marker=b'TouchControlEditState', dependency=None, command=0xc):
    load = b''
    if dependency:
        name = dependency.encode() + b'\0'
        size = (24 + len(name) + 7) // 8 * 8
        load = struct.pack('<6I', command, size, 24, 0, 0, 0) + name
        load = load.ljust(size, b'\0')
    return struct.pack('<8I', 0xfeedfacf, 0x0100000c, 0, kind, int(bool(load)), len(load), 0, 0) + load + marker
info = dict(CFBundleIdentifier=identity, CFBundleShortVersionString=version,
            CFBundleExecutable='Madeira', MadeiraCommit=source, MadeiraControllerEditor=1)
files = {'Info.plist': plistlib.dumps(info),
         'Madeira': macho(),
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
    write(dict(files, Madeira=macho(marker=b'old app')))
    rejected('editor absent from binary')
    write(dict(files, Madeira=b'not arm64 TouchControlEditState'))
    rejected('wrong executable architecture')
    debug = dict(files, Madeira=macho(marker=b'loader', dependency='@rpath/Madeira.debug.dylib'),
                 **{'Madeira.debug.dylib': macho(kind=6)})
    write(debug)
    assert verify()['editor_code'] == 'Madeira.debug.dylib'
    print('PASS: directly linked Xcode Debug app code')
    write(dict(debug, Madeira=macho(marker=b'loader')))
    rejected('unreferenced debug dylib')
    write(dict(debug, **{'Madeira.debug.dylib': macho(kind=6, marker=b'old app')}))
    rejected('editor missing from linked debug dylib')
    write(dict(debug, **{'Madeira.debug.dylib': macho(kind=2)}))
    rejected('executable posing as debug dylib')
    write({name: data for name, data in debug.items() if name != 'Madeira.debug.dylib'})
    rejected('missing linked debug dylib')
    for malformed in [b'', macho()[:20], struct.pack('<8I', 0xfeedfacf, 0x0100000c, 0, 2, 1, 8, 0, 0) + struct.pack('<2I', 0xc, 0)]:
        write(dict(files, Madeira=malformed))
        rejected('malformed Mach-O header/load table')
    write(files)
    data = path.read_bytes().replace(b'prefix fixture', b'broken fixture', 1)
    path.write_bytes(data)
    rejected('ZIP CRC corruption')

workflow = (root / '.github/workflows/build.yml').read_text()
assert 'feature/controller-editor-enhancements' in workflow
assert workflow.count('python3 tools/verify-controller-editor-ipa.py dist/Madeira.ipa --source "$(git rev-parse HEAD)"') == 2
def check_ipa_uploads(text):
    # Native artifacts also have 30-day retention. Check each actual IPA upload
    # instead of counting unrelated occurrences across the entire workflow.
    uploads = [step for step in re.split(r'(?m)^      - ', text)
               if re.search(r'(?m)^          name: Madeira-ipa$', step)]
    assert len(uploads) == 2, 'both normal and cached IPA uploads must exist'
    for step in uploads:
        assert step.startswith('uses: actions/upload-artifact@v4\n')
        for setting in ('path: dist/Madeira.ipa', 'retention-days: 30',
                        'if-no-files-found: error', 'overwrite: true'):
            assert '\n          ' + setting + '\n' in step, 'IPA upload missing ' + setting
    return uploads

ipa_uploads = check_ipa_uploads(workflow)
check_ipa_uploads(workflow + '\n      - uses: actions/upload-artifact@v4\n'
                  '        with:\n          name: native-fixture\n          retention-days: 30\n')
for step in ipa_uploads:
    for setting in ('retention-days: 30', 'if-no-files-found: error', 'overwrite: true'):
        broken_step = step.replace('          ' + setting + '\n', '', 1)
        try:
            check_ipa_uploads(workflow.replace(step, broken_step, 1))
        except AssertionError:
            pass
        else:
            raise AssertionError('accepted IPA upload without ' + setting)
print('PASS: each IPA upload retains 30 days and rejects missing retention/upload safeguards')
assert 'cancel-in-progress: false' in workflow
assert "GIT_CONFIG_COUNT: ${{ vars.MADEIRA_RPMALLOC_MIRROR || '1' }}" in workflow
pack = (root / 'tools/build/package-ipa.sh').read_text()
assert pack.index("info['MadeiraCommit'] = source") < pack.index('codesign --force --sign -')
assert 'python3 "$ROOT/tools/verify-controller-editor-ipa.py"' in pack
assert workflow.index('python3 tests/host/check-controller-editor.py') < workflow.index('  llvm:')
print('PASS: preflight, provenance-before-signing and artifact verification/retention wiring')
