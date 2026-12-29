"""Run with the system Python that has PyQGIS:  QT_QPA_PLATFORM=offscreen python3 scripts/test_layer_passport.py"""
import csv
import sys
import tempfile
from pathlib import Path

from qgis.core import QgsApplication, QgsFeature, QgsGeometry, QgsVectorLayer

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'plugins'))
from layer_passport.inspector import inspect_layers, write_csv  # noqa: E402

app = QgsApplication([], False)
app.initQgis()


def layer(uri, name, rows):
    result = QgsVectorLayer(uri, name, 'memory')
    features = []
    for wkt, value in rows:
        feature = QgsFeature(result.fields())
        if wkt:
            feature.setGeometry(QgsGeometry.fromWkt(wkt))
        feature.setAttribute('a', value)
        features.append(feature)
    result.dataProvider().addFeatures(features)
    return result


bad = layer('Polygon?crs=EPSG:4326&field=a:integer', 'bad', [
    ('Polygon((0 0, 1 1, 1 0, 0 1, 0 0))', 1),    # self-intersection
    ('Polygon((0 0, 1 0, 1 1, 0 0))', None),
    (None, 3),
])
clean = layer('Point?crs=EPSG:32638&field=a:integer', 'Clean', [('Point(500000 4600000)', 1)])
table = layer('None?field=a:integer', 'table', [(None, 1)])
nothing = layer('LineString?crs=EPSG:32638&field=a:integer', 'nothing', [])

rows = inspect_layers([clean, bad, table, nothing], 'en')
by_name = {row['name']: row for row in rows}
assert [row['name'] for row in rows] == ['bad', 'Clean', 'nothing', 'table']
assert (by_name['bad']['features'], by_name['bad']['empty'], by_name['bad']['invalid'], by_name['bad']['nulls']) == (3, 1, 1, 1)
assert all(word in by_name['bad']['notes'] for word in ('degrees', 'no geometry', 'Fix geometries'))
assert by_name['Clean']['notes'] == '' and by_name['Clean']['crs'] == 'EPSG:32638'
assert by_name['table']['notes'] == '' and by_name['table']['empty'] == 0
assert 'no features' in by_name['nothing']['notes']
assert bad.featureCount() == 3    # nothing was changed

with tempfile.TemporaryDirectory() as folder:
    target = Path(folder) / 'report.csv'
    write_csv(inspect_layers([bad], 'ka'), target, 'ka')
    with open(target, encoding='utf-8-sig', newline='') as handle:
        written = list(csv.reader(handle))
assert written[0][0] == 'შრე' and written[1][0] == 'bad' and len(written) == 2

for row in rows:
    print(row)
print('OK')
sys.stdout.flush()
app.exitQgis()
