"""Checks of the plugin's checker.  Run: python3 scripts/test_script_doctor.py"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'plugins' / 'script_doctor'))
from checker import check  # noqa: E402


class QgsProject:
    def instance(): pass
    def mapLayersByName(self): pass


ALGORITHMS = {'native:buffer': {'INPUT', 'DISTANCE', 'OUTPUT'}, 'native:clip': {'INPUT', 'OVERLAY', 'OUTPUT'}}


def messages(source, **kw):
    return ' | '.join(f'{f.line}:{f.level}:{f.message}:{f.advice}' for f in check(source, **kw))


# syntax errors are reported with their line, in both languages
assert messages("x = 1\nprint('a)\n").startswith('2:error:SyntaxError')
assert 'ფრჩხილი' in messages('print((1)\n', lang='ka')
# a correct script gives nothing
assert check("from qgis.core import *\nl = QgsVectorLayer('p', 'n', 'ogr')\nif not l.isValid():\n    pass\n") == []
# names bound in any usual way are not reported
assert check('import os\ndef f(a, *b, **c):\n    return a, b, c, os\nfor i in range(3):\n    print(i, iface)\n'
             'with open("x") as h:\n    [y for y in h]\ntry:\n    pass\nexcept Exception as e:\n    print(e)\n') == []

sample = (ROOT / 'docs/Programming/PyQGIS/sample_data/topic_13/broken_script.py').read_text(encoding='utf-8')
out = messages(sample, classes={'QgsProject': QgsProject}, algorithms=ALGORITHMS)
for expected in ('5:warning:Windows path', '6:warning:layer `roads`', '7:error:`QgsProject` has no `instence`',
                 'Did you mean `instance`', '7:warning:`mapLayersByName', '8:error:CRS', '10:warning:`startEditing()`',
                 '11:error:`QVariant.int`', '14:error:`lenght` is never defined', 'Did you mean `length`',
                 '17:error:algorithm `native:bufer`', '18:error:`native:clip` has no parameter `OVERLY`',
                 'Did you mean `OVERLAY`', '19:info:`== None`'):
    assert expected in out, (expected, out)
assert out.count('QVariant') and out.count('11:error') == 1, out
assert check('from qgis.core import *\nwith edit(1):\n    pass\n', classes={'edit': print}) == []
assert check('from qgis.core import *\nf = QgsProject()\nfor f in []:\n    print(f.name)\nget_ipython()\n', classes={'QgsProject': QgsProject}) == []
print('ok')

# the ZIP offered for download must match the sources
import zipfile  # noqa: E402
with zipfile.ZipFile(ROOT / 'docs/Programming/PyQGIS/sample_data/topic_13/script_doctor.zip') as archive:
    for name in archive.namelist():
        assert archive.read(name) == (ROOT / 'plugins' / name).read_bytes(), name + ': run make_script_doctor_zip.py'
print('zip ok')
