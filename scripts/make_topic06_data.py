"""მე-6 თემის სასწავლო მონაცემების აწყობა (ბუფერი, Dissolve, ამოჭრა).

გაშვება:
    python3 scripts/make_topic06_data.py <geofabrik_shp_საქაღალდე> <geostat_xlsx>

წყაროები:
    OSM     https://download.geofabrik.de/europe/georgia-latest-free.shp.zip
    საქსტატი https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx
ახალი ამონაწერით აწყობისას გვერდზე მითითებული რიცხვები შეიცვლება.
"""
import csv
import os
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

from qgis.core import (Qgis, QgsApplication, QgsCoordinateTransformContext, QgsFeature,
                       QgsFeatureRequest, QgsField, QgsGeometry, QgsVectorFileWriter,
                       QgsVectorLayer)
from qgis.PyQt.QtCore import QMetaType

from georgia_regions import full_regions

src, xlsx = sys.argv[1], sys.argv[2]
out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'Programming',
                       'PyQGIS', 'sample_data', 'topic_06')
tmp = tempfile.mkdtemp()
gpkg = os.path.join(tmp, 'topic06.gpkg')
csv_path = os.path.join(tmp, 'geostat_population_2024.csv')

app = QgsApplication([], False)
app.initQgis()


def read_xlsx(path):
    """პირველი ფურცლის სტრიქონები (openpyxl-ის გარეშე)."""
    ns = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    with zipfile.ZipFile(path) as z:
        shared = [''.join(t.text or '' for t in si.iter(ns + 't'))
                  for si in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        for row in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(ns + 'row'):
            cells = []
            for c in row.iter(ns + 'c'):
                v = c.find(ns + 'v')
                if v is not None:
                    cells.append(shared[int(v.text)] if c.get('t') == 's' else v.text)
            yield cells


def load(name):
    layer = QgsVectorLayer(os.path.join(src, name + '.shp'), name, 'ogr')
    assert layer.isValid(), name
    return layer


def number(text):
    return 0 if text.strip() == '-' else int(float(text))


# საქსტატი: ინგლისური სახელი -> (სულ, ქალაქი, სოფელი)
stat = {}
for r in read_xlsx(xlsx):
    if len(r) >= 8 and (r[0].startswith('C. ') or r[0].endswith(' Municipality')):
        key = r[0].replace('C. ', '').replace(' Municipality', '')
        stat[key] = (number(r[1]), number(r[4]), number(r[7]))
assert len(stat) == 64, len(stat)

# ინგლისური სახელი -> OSM-ის ქართული სახელი
KA = {'Tbilisi': 'თბილისი', 'Batumi': 'ბათუმი', 'Kutaisi': 'ქუთაისი', 'Poti': 'ფოთი',
      'Rustavi': 'რუსთავი'}
GEN = {'Keda': 'ქედის', 'Kobuleti': 'ქობულეთის', 'Shuakhevi': 'შუახევის',
       'Khelvachauri': 'ხელვაჩაურის', 'Khulo': 'ხულოს', 'Lanchkhuti': 'ლანჩხუთის',
       'Ozurgeti': 'ოზურგეთის', 'Chokhatauri': 'ჩოხატაურის', 'Baghdati': 'ბაღდათის',
       'Vani': 'ვანის', 'Zestaponi': 'ზესტაფონის', 'Terjola': 'თერჯოლის',
       'Samtredia': 'სამტრედიის', 'Sachkhere': 'საჩხერის', 'Tkibuli': 'ტყიბულის',
       'Tskaltubo': 'წყალტუბოს', 'Chiatura': 'ჭიათურის', 'Kharagauli': 'ხარაგაულის',
       'Khoni': 'ხონის', 'Akhmeta': 'ახმეტის', 'Gurjaani': 'გურჯაანის',
       'Dedoplistskaro': 'დედოფლისწყაროს', 'Telavi': 'თელავის', 'Lagodekhi': 'ლაგოდეხის',
       'Sagarejo': 'საგარეჯოს', 'Sighnagi': 'სიღნაღის', 'Kvareli': 'ყვარლის',
       'Dusheti': 'დუშეთის', 'Tianeti': 'თიანეთის', 'Mtskheta': 'მცხეთის',
       'Kazbegi': 'ყაზბეგის', 'Ambrolauri': 'ამბროლაურის', 'Lentekhi': 'ლენტეხის',
       'Oni': 'ონის', 'Tsageri': 'ცაგერის', 'Abasha': 'აბაშის', 'Zugdidi': 'ზუგდიდის',
       'Martvili': 'მარტვილის', 'Mestia': 'მესტიის', 'Senaki': 'სენაკის',
       'Chkhorotsku': 'ჩხოროწყუს', 'Tsalenjikha': 'წალენჯიხის', 'Khobi': 'ხობის',
       'Adigeni': 'ადიგენის', 'Aspindza': 'ასპინძის', 'Akhalkalaki': 'ახალქალაქის',
       'Akhaltsikhe': 'ახალციხის', 'Borjomi': 'ბორჯომის', 'Ninotsminda': 'ნინოწმინდის',
       'Bolnisi': 'ბოლნისის', 'Gardabani': 'გარდაბნის', 'Dmanisi': 'დმანისის',
       'Tetritskaro': 'თეთრიწყაროს', 'Marneuli': 'მარნეულის', 'Tsalka': 'წალკის',
       'Gori': 'გორის', 'Kaspi': 'კასპის', 'Kareli': 'ქარელის', 'Khashuri': 'ხაშურის'}
KA.update({k: v + ' მუნიციპალიტეტი' for k, v in GEN.items()})
assert set(KA) == set(stat), set(KA) ^ set(stat)

with open(csv_path, 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow(['name', 'name_en', 'total', 'urban', 'rural'])
    for en, values in stat.items():
        w.writerow([KA[en], en, *values])


def write(name, kind, fields, rows):
    mem = QgsVectorLayer(kind + '?crs=EPSG:4326', name, 'memory')
    mem.dataProvider().addAttributes([QgsField(f, QMetaType.Type.QString) for f in fields])
    mem.updateFields()
    feats = []
    for geom, values in rows:
        f = QgsFeature(mem.fields())
        if kind != 'Point':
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


def simple(geom, tolerance):
    return geom.simplify(tolerance).makeValid()


# მუნიციპალიტეტები (თბილისი OSM-ში admin_level4-ია)
adm = load('gis_osm_adminareas_a_free_1')
found = {}
for f in adm.getFeatures():
    level, name = f['fclass'], f['name']
    if (level == 'admin_level6' and name in KA.values()) or (level == 'admin_level4' and name == 'თბილისი'):
        assert name not in found, name
        found[name] = simple(QgsGeometry(f.geometry()), 0.001)
assert len(found) == 64, set(KA.values()) - set(found)
write('municipalities', 'MultiPolygon', ['name'], [(g, [n]) for n, g in found.items()])


# რეგიონები სრული ტერიტორიით (აფხაზეთი და გაერთიანებული შიდა ქართლი)
regions = {n: simple(g, 0.001) for n, (_, g) in full_regions(src).items()}
write('regions', 'MultiPolygon', ['name'], [(QgsGeometry(g), [n]) for n, g in regions.items()])

# ნაწილები, სადაც საქსტატის მონაცემი არ არის: რუკაზე ნაცრისფრად ჩანს
with_data = QgsGeometry.unaryUnion(list(found.values())).buffer(0.003, 4)
gaps = []
for name, geom in regions.items():
    pieces = [p for p in geom.difference(with_data).asGeometryCollection() if p.area() > 0.002]
    if pieces:
        gaps.append((QgsGeometry.collectGeometry(pieces), [name]))
write('no_data', 'MultiPolygon', ['name'], gaps)

# Geofabrik-ის ამონაწერი საზღვარს სცდება, ამიტომ ობიექტებს ქვეყნის კონტურით ვჭრით
country = QgsGeometry.unaryUnion(list(regions.values()))
# გამარტივებულ საზღვრებს შორის ვიწრო ღრიჭოებია; მცირე ბუფერის გარეშე საზღვრის გასწვრივ
# მიმავალი გზები და მდინარეები წყვეტილად ამოიჭრებოდა
country = country.buffer(0.003, 4)
engine = QgsGeometry.createGeometryEngine(country.constGet())
engine.prepareGeometry()


def lines(layer_name, classes, tolerance=0.0005):
    layer = load(layer_name)
    expr = '"fclass" IN (%s)' % ','.join("'%s'" % c for c in classes)
    for f in layer.getFeatures(QgsFeatureRequest().setFilterExpression(expr)):
        geom = simple(QgsGeometry(f.geometry()), tolerance)
        if not engine.intersects(geom.constGet()):
            continue
        if not engine.contains(geom.constGet()):
            geom = geom.intersection(country)
            geom.convertGeometryCollectionToSubclass(Qgis.GeometryType.Line)
        if not geom.isEmpty() and geom.type() == Qgis.GeometryType.Line:
            yield geom, [f['fclass'], f['name']]


write('roads', 'MultiLineString', ['fclass', 'name'],
      lines('gis_osm_roads_free_1', ['motorway', 'trunk', 'primary']))
write('rivers', 'MultiLineString', ['fclass', 'name'],
      lines('gis_osm_waterways_free_1', ['river']))


def hospitals():
    wanted = QgsFeatureRequest().setFilterExpression('"fclass" = \'hospital\'')
    for f in load('gis_osm_pois_free_1').getFeatures(wanted):
        yield QgsGeometry(f.geometry()), [f['name']]
    for f in load('gis_osm_pois_a_free_1').getFeatures(wanted):
        yield QgsGeometry(f.geometry()).pointOnSurface(), [f['name']]


write('hospitals', 'Point', ['name'],
      [(g, a) for g, a in hospitals() if engine.intersects(g.constGet())])

os.makedirs(out_dir, exist_ok=True)
with zipfile.ZipFile(os.path.join(out_dir, 'topic06_data.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
    z.write(gpkg, 'topic06.gpkg')
    z.write(csv_path, 'geostat_population_2024.csv')
print('ok')
