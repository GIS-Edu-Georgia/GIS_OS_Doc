"""მე-7 თემის სასწავლო მონაცემების აწყობა (ვექტორული ობიექტების გაერთიანება).

გაშვება:
    python3 scripts/make_topic07_data.py <geofabrik_shp_საქაღალდე> <geostat_xlsx>

მუნიციპალიტეტები და მოსახლეობა აღებულია მე-6 თემის ფაილიდან (ჯერ ის უნდა იყოს აგებული);
აქ ემატება რეგიონის ველი, საქსტატის რეგიონული ჯამები და გზები/მდინარეები.
"""
import csv
import io
import os
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

from qgis.core import (Qgis, QgsApplication, QgsCoordinateTransformContext, QgsFeature,
                       QgsFeatureRequest, QgsField, QgsGeometry, QgsVectorFileWriter,
                       QgsVectorLayer)
from qgis.PyQt.QtCore import QMetaType

from georgia_regions import ABKHAZIA, ADJARA, full_regions

src, xlsx = sys.argv[1], sys.argv[2]
data = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'Programming',
                    'PyQGIS', 'sample_data')
tmp = tempfile.mkdtemp()
gpkg = os.path.join(tmp, 'topic07.gpkg')
with zipfile.ZipFile(os.path.join(data, 'topic_06', 'topic06_data.zip')) as z:
    z.extractall(tmp)

app = QgsApplication([], False)
app.initQgis()

# საქსტატი: რეგიონის სტრიქონს მოსდევს მისი მუნიციპალიტეტები
REGIONS = {'C. Tbilisi': 'თბილისი', 'Adjara A.R.': 'აჭარა', 'Guria': 'გურია', 'Imereti': 'იმერეთი',
           'Kakheti': 'კახეთი', 'Mtskheta-Mtianeti': 'მცხეთა-მთიანეთი',
           'Racha-Lechkhumi and Kvemo Svaneti': 'რაჭა-ლეჩხუმი და ქვემო სვანეთი',
           'Samegrelo-Zemo Svaneti': 'სამეგრელო-ზემო სვანეთი',
           'Samtskhe-Javakheti': 'სამცხე-ჯავახეთი', 'Kvemo Kartli': 'ქვემო ქართლი',
           'Shida Kartli': 'შიდა ქართლი'}
ns = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
region_of, region_total, current = {}, {}, None
with zipfile.ZipFile(xlsx) as z:
    shared = [''.join(t.text or '' for t in si.iter(ns + 't'))
              for si in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    for row in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(ns + 'row'):
        cells = [shared[int(c.find(ns + 'v').text)] if c.get('t') == 's' else c.find(ns + 'v').text
                 for c in row.iter(ns + 'c') if c.find(ns + 'v') is not None]
        if not cells:
            continue
        name = cells[0]
        if name in REGIONS:
            current = REGIONS[name]
            region_total[current] = int(float(cells[1]))
        if name.startswith('C. ') or name.endswith(' Municipality'):
            region_of[name.replace('C. ', '').replace(' Municipality', '')] = current
assert len(region_total) == 11 and len(region_of) == 64

with open(os.path.join(tmp, 'geostat_population_2024.csv'), encoding='utf-8') as fh:
    rows = list(csv.DictReader(fh))
region_by_ka = {r['name']: region_of[r['name_en']] for r in rows}
for region, total in region_total.items():
    assert total == sum(int(r['total']) for r in rows if region_by_ka[r['name']] == region), region


def write(name, kind, fields, records):
    mem = QgsVectorLayer(kind + '?crs=EPSG:4326', name, 'memory')
    mem.dataProvider().addAttributes([QgsField(f, QMetaType.Type.QString) for f in fields])
    mem.updateFields()
    feats = []
    for geom, values in records:
        f = QgsFeature(mem.fields())
        geom.convertToMultiType()
        f.setGeometry(geom)
        f.setAttributes(values)
        feats.append(f)
    ok, _ = mem.dataProvider().addFeatures(feats)
    assert ok, name
    opts = QgsVectorFileWriter.SaveVectorOptions()
    opts.driverName = 'GPKG'
    opts.layerName = name
    if os.path.exists(gpkg):
        opts.actionOnExistingFile = QgsVectorFileWriter.CreateOrOverwriteLayer
    res = QgsVectorFileWriter.writeAsVectorFormatV3(mem, gpkg, QgsCoordinateTransformContext(), opts)
    assert res[0] == QgsVectorFileWriter.NoError, res
    print(name, len(feats))


mun = QgsVectorLayer(os.path.join(tmp, 'topic06.gpkg') + '|layername=municipalities', 'm', 'ogr')
assert mun.isValid()
records = [(QgsGeometry(f.geometry()), [f['name'], region_by_ka[f['name']]]) for f in mun.getFeatures()]
write('municipalities', 'MultiPolygon', ['name', 'region'], records)

# რეგიონები სრული ტერიტორიით; სახელები საქსტატის ცხრილის შესაბამისად
SHORT = {ABKHAZIA: 'აფხაზეთი', ADJARA: 'აჭარა'}
full = {SHORT.get(n, n): g.simplify(0.001).makeValid() for n, (_, g) in full_regions(src).items()}
write('regions', 'MultiPolygon', ['region'], [(QgsGeometry(g), [n]) for n, g in full.items()])
country = QgsGeometry.unaryUnion(list(full.values()))

# გამარტივებულ საზღვრებს შორის ვიწრო ღრიჭოებია; მცირე ბუფერის გარეშე საზღვრის გასწვრივ
# მიმავალი გზები და მდინარეები წყვეტილად ამოიჭრებოდა
country = country.buffer(0.003, 4)
engine = QgsGeometry.createGeometryEngine(country.constGet())
engine.prepareGeometry()


def lines(layer_name, classes, fields):
    layer = QgsVectorLayer(os.path.join(src, layer_name + '.shp'), layer_name, 'ogr')
    assert layer.isValid(), layer_name
    expr = '"fclass" IN (%s)' % ','.join("'%s'" % c for c in classes)
    for f in layer.getFeatures(QgsFeatureRequest().setFilterExpression(expr)):
        geom = QgsGeometry(f.geometry())
        if not engine.intersects(geom.constGet()):
            continue
        if not engine.contains(geom.constGet()):
            geom = geom.intersection(country)
            geom.convertGeometryCollectionToSubclass(Qgis.GeometryType.Line)
        # simplify() ბოლო წერტილებს ინარჩუნებს, ამიტომ მონაკვეთების კავშირი არ ირღვევა
        geom = geom.simplify(0.0002)
        if not geom.isEmpty() and geom.type() == Qgis.GeometryType.Line:
            yield geom, [f[x] for x in fields]


write('roads', 'MultiLineString', ['fclass', 'name', 'ref'],
      lines('gis_osm_roads_free_1', ['motorway', 'trunk', 'primary', 'secondary'],
            ['fclass', 'name', 'ref']))
write('rivers', 'MultiLineString', ['name'],
      lines('gis_osm_waterways_free_1', ['river'], ['name']))

out_dir = os.path.join(data, 'topic_07')
os.makedirs(out_dir, exist_ok=True)
with zipfile.ZipFile(os.path.join(out_dir, 'topic07_data.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
    z.write(gpkg, 'topic07.gpkg')
    z.write(os.path.join(tmp, 'geostat_population_2024.csv'), 'geostat_population_2024.csv')
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(['region', 'total'])
    w.writerows(region_total.items())
    z.writestr('geostat_regions_2024.csv', out.getvalue())
print('ok')
