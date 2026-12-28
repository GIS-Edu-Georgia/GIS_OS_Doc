"""მე-8 თემის notebook-ის აწყობა (უჯრები აქ რედაქტირდება).

გაშვება:  python3 scripts/make_topic08_notebook.py
შედეგებიანი ვერსიისთვის საჭიროა გაშვებული PostGIS და QGIS + jupyterlab გარემო:
          jupyter nbconvert --to notebook --execute --inplace <notebook>
"""
import json
import os

CELLS = []


def md(text):
    CELLS.append(('markdown', text.strip('\n')))


def code(text):
    CELLS.append(('code', text.strip('\n')))


md(r'''
# მონაცემთა ბაზასთან მუშაობა PyQGIS-ით (PostGIS)

**თემა IX** · გეოსაინფორმაციო სისტემების პროგრამირება

ამ notebook-ში საქართველოს მონაცემებს **PostGIS** ბაზაში ჩავტვირთავთ და Python-იდან ვმართავთ:

1. ბაზასთან დაკავშირება და შრეების ჩატვირთვა;
2. SQL მოთხოვნები: ატრიბუტული, სივრცითი, აგრეგაცია;
3. მოთხოვნის შედეგი QGIS შრედ, სიმბოლიზირება;
4. გეომეტრიის ცვლილება და საკოორდინატო სისტემის შეცვლა;
5. ექსპორტი და ავტომატიზაცია.

```mermaid
flowchart LR
    A[GeoPackage + CSV] -->|იმპორტი| B[(PostGIS)]
    B -->|SQL| C[შედეგი]
    C -->|uri.setDataSource| D[QGIS შრე]
    D --> E[სიმბოლიზირება]
    D --> F[GeoPackage / GeoJSON / CSV]
```
''')

md(r'''
## მონაცემების წყაროები

| მონაცემი | წყარო | ბმული |
|---|---|---|
| მოსახლეობა (მუნიციპალიტეტები, რეგიონები) | **პირველწყარო: საქართველოს სტატისტიკის ეროვნული სამსახური (საქსტატი)**, 2024 წლის მოსახლეობის აღწერა (14.11.2024) | [ცხრილი (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [აღწერის საბოლოო შედეგები (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| საზღვრები, გზები, მდინარეები, საავადმყოფოები | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), 2026-10-13-ის ამონაწერი | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |

საზღვრები დამუშავებულია სასწავლოდ: აფხაზეთი და შიდა ქართლი საქართველოს ტერიტორიის შემადგენელი ნაწილებია.

**დოკუმენტაცია:** [PostGIS](https://postgis.net/documentation/), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing ალგორითმები](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**ინსტალაცია:** [Jupyter Notebook-ისა და QGIS plugin-ის დაყენება](installation.md).
''')

md(r'''
## გარემოს მომზადება

საჭიროა **გაშვებული PostgreSQL + PostGIS**. თუ არ გაქვს, ყველაზე მოკლე გზა Docker-ია:

```bash
docker run -d --name gis-postgis -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=gis_course -p 127.0.0.1:5432:5432 postgis/postgis:17-3.5
```

Windows-ზე შეგიძლია PostgreSQL-ის ინსტალატორი და **Stack Builder**-იდან PostGIS. შემდეგ შექმენი ბაზა `gis_course`.

notebook გაუშვი ცალკე **JupyterLab**-ში, რომელიც QGIS-ის Python-ს ხედავს (იხ. [VI თემის](buffer_dissolve_clip_ipyleaflet.ipynb) ინსტრუქცია), ან QGIS-ის **Notebook** plugin-ში.

> ონლაინ Binder-ში ეს notebook არ გაეშვება: იქ მონაცემთა ბაზის სერვერი არ არის.
''')

md(r'''
## კავშირის პარამეტრები

პაროლს კოდში ნუ ჩაწერ, როცა ბაზა ნამდვილია. აქ პარამეტრები გარემოს ცვლადებიდან იკითხება, ნაგულისხმევი მნიშვნელობები კი ზემოთ მოცემულ სასწავლო კონტეინერს ემთხვევა.
''')

code(r'''
# მხოლოდ Google Colab-ისთვის (სხვაგან ეს უჯრა არაფერს აკეთებს): QGIS-ის დაყენება.
# პირველ გაშვებას რამდენიმე წუთი სჭირდება და სესია თავიდან ჩაიტვირთება;
# ამის შემდეგ notebook გაუშვი ზემოდან ხელახლა.
import importlib.util
import subprocess
import sys

if 'google.colab' in sys.modules and importlib.util.find_spec('qgis') is None:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--pre', 'condacolab'], check=True)
    import condacolab
    condacolab.install(dependencies={'qgis': '3.44.*'})
''')

code(r'''
import os
import sys
import csv
import zipfile
import urllib.request
from pathlib import Path

PG = {
    'host': os.environ.get('PGHOST', 'localhost'),
    'port': os.environ.get('PGPORT', '5432'),
    'database': os.environ.get('PGDATABASE', 'gis_course'),
    'user': os.environ.get('PGUSER', 'postgres'),
    'password': os.environ.get('PGPASSWORD', 'postgres'),   # მხოლოდ სასწავლო კონტეინერი
}
SCHEMA = 'topic08'   # ყველაფერს ცალკე სქემაში ვქმნით

from qgis.core import QgsApplication

if QgsApplication.instance() is None:
    os.environ['QT_QPA_PLATFORM'] = 'offscreen'
    qgs = QgsApplication([], False)
    qgs.initQgis()

sys.path.append(os.path.join(QgsApplication.pkgDataPath(), 'python', 'plugins'))
import processing
from processing.core.Processing import Processing
Processing.initialize()

from qgis.core import (
    Qgis, QgsVectorLayer, QgsDataSourceUri, QgsProviderRegistry, QgsProject,
    QgsVectorLayerExporter, QgsVectorFileWriter, QgsExpression,
    QgsCoordinateReferenceSystem, QgsMapSettings, QgsMapRendererParallelJob,
    QgsGraduatedSymbolRenderer, QgsRendererRange, QgsCategorizedSymbolRenderer,
    QgsRendererCategory, QgsSingleSymbolRenderer, QgsFillSymbol, QgsLineSymbol,
    QgsMarkerSymbol,
)
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor

print('QGIS', Qgis.QGIS_VERSION)
''')

md(r'''
## 1. დაკავშირება

`QgsDataSourceUri` კავშირის აღწერაა, `createConnection()` კი ობიექტს აბრუნებს, რომლითაც SQL-ს ვასრულებთ.
''')

code(r'''
uri = QgsDataSourceUri()
uri.setConnection(PG['host'], PG['port'], PG['database'], PG['user'], PG['password'])

postgres = QgsProviderRegistry.instance().providerMetadata('postgres')
conn = postgres.createConnection(uri.uri(False), {})

def sql(query):
    """SQL-ის შესრულება; აბრუნებს სტრიქონების სიას."""
    return conn.executeSql(query)

def show(query):
    """SELECT-ის შედეგი ცხრილის სახით."""
    result = conn.execSql(query)
    header = result.columns()
    rows = [[('' if v is None else str(v)) for v in row] for row in result.rows()]
    if not rows:
        print('(შედეგი ცარიელია)')
        return
    widths = [max(len(str(x)) for x in col) for col in zip(header, *rows)]
    for row in [header, ['-' * w for w in widths], *rows]:
        print('  '.join(f'{v:<{w}}' for v, w in zip(row, widths)))

sql('CREATE EXTENSION IF NOT EXISTS postgis')
print(sql('SELECT postgis_lib_version()')[0][0])
''')

md(r'''
> `DROP SCHEMA ... CASCADE` შლის **მხოლოდ** `topic08` სქემას, რომ notebook თავიდან გაშვებადი იყოს. ამ სახელის სქემა საკუთარი მონაცემებისთვის ნუ გამოიყენებ.
''')

code(r'''
sql(f'DROP SCHEMA IF EXISTS {SCHEMA} CASCADE')
sql(f'CREATE SCHEMA {SCHEMA}')
''')

md(r'''
## 2. მონაცემების ჩატვირთვა

ვიყენებთ VI თემის ფაილებს (OpenStreetMap, © contributors, ODbL; საქსტატის 2024 წლის აღწერა).
''')

code(r'''
URL = 'https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_06/topic06_data.zip'
DATA = Path.home() / 'qgis_topic08'
DATA.mkdir(exist_ok=True)

if not (DATA / 'topic06.gpkg').exists():
    archive = DATA / 'topic06_data.zip'
    local = Path('../../sample_data/topic_06') / archive.name
    if local.exists():      # რეპოზიტორიის ასლში (მაგ. Binder) ფაილი უკვე გვაქვს
        import shutil
        shutil.copy(local, archive)
    else:
        urllib.request.urlretrieve(URL, archive)
    with zipfile.ZipFile(archive) as z:
        z.extractall(DATA)
''')

md(r'''
`QgsVectorLayerExporter.exportLayer()` შრეს ბაზის ცხრილად წერს. ცხრილს ვაძლევთ: სქემას, სახელს, გეომეტრიის ველს (`geom`) და პირველად გასაღებს (`id`).
''')

code(r'''
def target(table, geom='geom', key='id'):
    t = QgsDataSourceUri(uri.uri(False))
    t.setDataSource(SCHEMA, table, geom, '', key)
    return t.uri(False)

def import_layer(name):
    layer = QgsVectorLayer(f"{DATA / 'topic06.gpkg'}|layername={name}", name, 'ogr')
    assert layer.isValid(), name
    error, message = QgsVectorLayerExporter.exportLayer(
        layer, target(name), 'postgres', layer.crs(), False, {'lowercaseFieldNames': True})
    assert error == Qgis.VectorExportResult.Success, message
    # სივრცითი ინდექსის გარეშე დიდ ცხრილზე სივრცითი მოთხოვნა ნელია
    sql(f'CREATE INDEX IF NOT EXISTS {name}_geom_idx ON {SCHEMA}.{name} USING gist (geom)')
    sql(f'ANALYZE {SCHEMA}.{name}')
    print(f'{name:15} {sql(f"SELECT count(*) FROM {SCHEMA}.{name}")[0][0]:>6}')

for name in ('municipalities', 'regions', 'roads', 'rivers', 'hospitals'):
    import_layer(name)
''')

md(r'''
### CSV ცხრილი SQL-ით

ატრიბუტულ (გეომეტრიის გარეშე) ცხრილს პირდაპირ SQL-ით ვქმნით. ტექსტურ მნიშვნელობებს `QgsExpression.quotedString()` უსაფრთხოდ ასხამს ბრჭყალებში: ხელით შეწებება SQL injection-ის რისკია.
''')

code(r'''
sql(f"""CREATE TABLE {SCHEMA}.population (
    name text PRIMARY KEY, total integer, urban integer, rural integer)""")

with open(DATA / 'geostat_population_2024.csv', encoding='utf-8') as f:
    values = ',\n'.join(
        f"({QgsExpression.quotedString(r['name'])}, {int(r['total'])}, {int(r['urban'])}, {int(r['rural'])})"
        for r in csv.DictReader(f))
sql(f'INSERT INTO {SCHEMA}.population VALUES {values}')

show(f'SELECT count(*) AS municipalities, sum(total) AS population FROM {SCHEMA}.population')
''')

md(r'''
## 3. SQL მოთხოვნები

### 3.1 ატრიბუტული: `WHERE`, `ORDER BY`, `LIMIT`
''')

code(r'''
show(f"""
SELECT name, total, rural,
       round(100.0 * rural / total, 1) AS rural_pct
FROM {SCHEMA}.population
WHERE total > 50000 AND rural > urban
ORDER BY total DESC
LIMIT 8
""")
''')

md(r'''
### 3.2 შეერთება (`JOIN`) და ფართობი

`geometry` ტიპი EPSG:4326-ში ფართობს გრადუსებში ითვლის. `geom::geography` კი დედამიწის ზედაპირზე **მეტრებში** გვაძლევს.
''')

code(r'''
show(f"""
SELECT m.name, p.total,
       round((ST_Area(m.geom::geography) / 1e6)::numeric, 1) AS area_km2,
       round((p.total / (ST_Area(m.geom::geography) / 1e6))::numeric, 1) AS density
FROM {SCHEMA}.municipalities m
JOIN {SCHEMA}.population p USING (name)
ORDER BY density DESC
LIMIT 5
""")
''')

md(r'''
### 3.3 სივრცითი შეერთება: `ST_Contains`, `ST_Intersects`

რამდენი საავადმყოფოა თითო რეგიონში (OSM-ის მიხედვით)? `LEFT JOIN` უსაავადმყოფო რეგიონსაც ტოვებს სიაში.
''')

code(r'''
show(f"""
SELECT r.name AS region, count(h.id) AS hospitals
FROM {SCHEMA}.regions r
LEFT JOIN {SCHEMA}.hospitals h ON ST_Contains(r.geom, h.geom)
GROUP BY r.name
ORDER BY hospitals DESC
""")
''')

md(r'''
### 3.4 მანძილი: `ST_DWithin`

რომელი მუნიციპალიტეტის „შიდა წერტილიდან“ (`ST_PointOnSurface`) არის უახლოესი საავადმყოფო 10 კმ-ზე შორს? `ST_DWithin` ინდექსის გამოყენება შეუძლია და `geography`-ზე მანძილს მეტრებში იღებს.
''')

code(r'''
show(f"""
SELECT m.name, p.total,
       round((min(ST_Distance(ST_PointOnSurface(m.geom)::geography, h.geom::geography)) / 1000)::numeric, 1)
           AS nearest_km
FROM {SCHEMA}.municipalities m
JOIN {SCHEMA}.population p USING (name)
CROSS JOIN {SCHEMA}.hospitals h
WHERE NOT EXISTS (
    SELECT 1 FROM {SCHEMA}.hospitals x
    WHERE ST_DWithin(ST_PointOnSurface(m.geom)::geography, x.geom::geography, 10000))
GROUP BY m.name, p.total
ORDER BY nearest_km DESC
LIMIT 10
""")
''')

md(r'''
### 3.5 აგრეგაცია: გზების სიგრძე რეგიონებში

`ST_Intersection` გზას რეგიონის საზღვარზე ჭრის, `ST_Length(...::geography)` კი სიგრძეს ითვლის.
''')

code(r'''
road_sql = f"""
SELECT r.name AS region,
       round((sum(ST_Length(ST_Intersection(r.geom, d.geom)::geography)) / 1000)::numeric) AS road_km
FROM {SCHEMA}.regions r
JOIN {SCHEMA}.roads d ON ST_Intersects(r.geom, d.geom)
GROUP BY r.name
ORDER BY road_km DESC
"""
show(road_sql)
''')

md(r'''
### 3.6 ინდექსის შემოწმება: `EXPLAIN`
''')

code(r'''
for row in sql(f"""EXPLAIN SELECT * FROM {SCHEMA}.roads
    WHERE ST_Intersects(geom, ST_MakeEnvelope(41.6, 41.6, 41.7, 41.7, 4326))"""):
    print(row[0])
''')

md(r'''
## 4. მოთხოვნის შედეგი QGIS შრედ

`setDataSource('', '(SELECT ...)', 'geom', '', 'id')` — ცხრილის სახელის ნაცვლად ფრჩხილებში ჩასმული მოთხოვნა. აუცილებელია **უნიკალური** მთელი ველი (`id`).

დავფაროთ ოკუპირებული ტერიტორიებიც: მონაცემი თუ არ არის, პოლიგონი მაინც უნდა ჩანდეს.
''')

code(r'''
def query_layer(query, name, geom='geom', key='id'):
    u = QgsDataSourceUri(uri.uri(False))
    u.setDataSource('', f'({query})', geom, '', key)
    layer = QgsVectorLayer(u.uri(False), name, 'postgres')
    assert layer.isValid(), layer.error().message()
    return layer

density = query_layer(f"""
SELECT m.id, m.name, m.geom,
       (p.total / (ST_Area(m.geom::geography) / 1e6))::float8 AS density
FROM {SCHEMA}.municipalities m
JOIN {SCHEMA}.population p USING (name)
""", 'density')

regions = query_layer(f'SELECT id, name, geom FROM {SCHEMA}.regions', 'regions')
print(density.featureCount(), regions.featureCount())
''')

md(r'''
## 5. სიმბოლიზირება

### გრადუირებული (რიცხვითი ველი)

თითო `QgsRendererRange` ერთი კლასია: ქვედა და ზედა ზღვარი, სიმბოლო, წარწერა.
''')

code(r'''
def fill(color, outline='#555555', width=0.2):
    return QgsFillSymbol.createSimple(
        {'color': color, 'outline_color': outline, 'outline_width': str(width)})

classes = [(0, 20, '#ffffb2'), (20, 40, '#fecc5c'), (40, 80, '#fd8d3c'),
           (80, 300, '#f03b20'), (300, 100000, '#bd0026')]
ranges = [QgsRendererRange(low, high, fill(color), f'{low}–{high}') for low, high, color in classes]
density.setRenderer(QgsGraduatedSymbolRenderer('density', ranges))

# რეგიონები ფონად: ნაცრისფერი იქ, სადაც მუნიციპალური მონაცემი არ არის
regions.setRenderer(QgsSingleSymbolRenderer(fill('#bdbdbd', '#000000', 0.4)))
''')

md(r'''
რუკას `QgsMapRendererParallelJob` სურათად ხატავს. შრეების სიაში **პირველი ზემოდან** დევს.
''')

code(r'''
def render(layers, filename, width=1100, height=560):
    settings = QgsMapSettings()
    settings.setLayers(layers)
    settings.setDestinationCrs(QgsCoordinateReferenceSystem('EPSG:32638'))
    settings.setBackgroundColor(QColor('white'))
    # ექსტენტი რეგიონებისა (გადაპროექტებული), მცირე მინდვრით
    extent = settings.layerExtentToOutputExtent(layers[-1], layers[-1].extent())
    settings.setExtent(extent.buffered(extent.width() * 0.02))
    settings.setOutputSize(QSize(width, height))
    job = QgsMapRendererParallelJob(settings)
    job.start()
    job.waitForFinished()
    path = DATA / filename
    job.renderedImage().save(str(path))
    try:
        get_ipython()
    except NameError:                 # QGIS-ის Notebook plugin: სურათს ცალკე ფანჯარაში ვხსნით
        import webbrowser
        webbrowser.open(path.as_uri())
        print('რუკა შენახულია:', path)
    else:
        from IPython.display import Image, display
        display(Image(filename=str(path)))

render([density, regions], 'density.png')
''')

md(r'''
### კატეგორიზებული (ტექსტური ველი)
''')

code(r'''
roads = query_layer(f'SELECT id, fclass, geom FROM {SCHEMA}.roads', 'roads')
styles = [('motorway', '#d7191c', 1.0), ('trunk', '#fd8d3c', 0.7), ('primary', '#2b83ba', 0.4)]
categories = [QgsRendererCategory(value, QgsLineSymbol.createSimple(
    {'color': color, 'width': str(width)}), value) for value, color, width in styles]
roads.setRenderer(QgsCategorizedSymbolRenderer('fclass', categories))

background = query_layer(f'SELECT id, geom FROM {SCHEMA}.regions', 'background')
background.setRenderer(QgsSingleSymbolRenderer(fill('#f2f2f2', '#888888', 0.3)))

hospitals = query_layer(f'SELECT id, geom FROM {SCHEMA}.hospitals', 'hospitals')
hospitals.setRenderer(QgsSingleSymbolRenderer(QgsMarkerSymbol.createSimple(
    {'color': '#08306b', 'size': '1.6', 'outline_color': 'white'})))

render([hospitals, roads, background], 'roads.png')
''')

md(r'''
## 6. გეომეტრიის ცვლილება

### 6.1 SQL-ით: ახალი ველი და `UPDATE`

საწყის გეომეტრიას არ ვაფუჭებთ: გამარტივებულს ცალკე ველში ვწერთ.
''')

code(r'''
sql(f'ALTER TABLE {SCHEMA}.regions ADD COLUMN geom_simple geometry(MultiPolygon, 4326)')
sql(f"""UPDATE {SCHEMA}.regions
        SET geom_simple = ST_Multi(ST_SimplifyPreserveTopology(geom, 0.02))""")

show(f"""SELECT sum(ST_NPoints(geom)) AS points_before,
                sum(ST_NPoints(geom_simple)) AS points_after
         FROM {SCHEMA}.regions""")
''')

md(r'''
### 6.2 PyQGIS-ით: რედაქტირების სესია

`startEditing()` → ცვლილება → `commitChanges()`. შეცდომისას `rollBack()` ყველაფერს აუქმებს. ცვლილებისთვის შრე ცხრილიდან უნდა იყოს ჩატვირთული (მოთხოვნის შრე მხოლოდ წასაკითხია).
''')

code(r'''
editable = QgsVectorLayer(target('hospitals'), 'hospitals', 'postgres')
feature = next(editable.getFeatures())
before = feature.geometry().asWkt(5)

geometry = feature.geometry()
geometry.translate(0.001, 0)                      # დაახლოებით 80 მ აღმოსავლეთით

editable.startEditing()
editable.changeGeometry(feature.id(), geometry)
assert editable.commitChanges(), editable.commitErrors()

print('იყო :', before)
print('გახდა:', sql(f'SELECT ST_AsText(geom, 5) FROM {SCHEMA}.hospitals WHERE id = {feature.id()}')[0][0])

# ვაბრუნებთ საწყის მდგომარეობას
geometry.translate(-0.001, 0)
editable.startEditing()
editable.changeGeometry(feature.id(), geometry)
editable.commitChanges()
''')

md(r'''
## 7. საკოორდინატო სისტემის შეცვლა

| ფუნქცია | რას აკეთებს |
|---|---|
| `ST_Transform(geom, 32638)` | კოორდინატებს **გადათვლის** ახალ სისტემაში |
| `ST_SetSRID(geom, 4326)` | მხოლოდ **ეტიკეტს** უცვლის, კოორდინატები იგივეა |
| `native:reprojectlayer` | QGIS-ის ალგორითმი, გამოდის ახალი შრე |

`VIEW` გადაპროექტებულ ვერსიას ინახავს მოთხოვნის სახით: მონაცემი არ დუბლირდება.
''')

code(r'''
sql(f"""CREATE VIEW {SCHEMA}.municipalities_utm AS
    SELECT id, name, ST_Transform(geom, 32638)::geometry(MultiPolygon, 32638) AS geom
    FROM {SCHEMA}.municipalities""")

utm = QgsVectorLayer(target('municipalities_utm'), 'utm', 'postgres')
assert utm.isValid()
print(utm.crs().authid(), utm.featureCount())

show(f"""SELECT name, round((ST_Area(geom) / 1e6)::numeric, 1) AS utm_km2
         FROM {SCHEMA}.municipalities_utm ORDER BY utm_km2 DESC LIMIT 3""")
''')

code(r'''
# იგივე QGIS-ის ალგორითმით: შედეგი დროებითი შრეა
reprojected = processing.run('native:reprojectlayer', {
    'INPUT': regions, 'TARGET_CRS': 'EPSG:32637', 'OUTPUT': 'memory:'})['OUTPUT']
print(reprojected.crs().authid(), reprojected.featureCount())
''')

md(r'''
## 8. ექსპორტი
''')

code(r'''
def export(layer, path, driver, crs=None, layer_name=None):
    options = QgsVectorFileWriter.SaveVectorOptions()
    options.driverName = driver
    options.fileEncoding = 'UTF-8'
    if layer_name:
        options.layerName = layer_name
    if crs:
        from qgis.core import QgsCoordinateTransform
        options.ct = QgsCoordinateTransform(layer.crs(), QgsCoordinateReferenceSystem(crs),
                                            QgsProject.instance())
    if driver == 'CSV':
        options.layerOptions = ['GEOMETRY=AS_WKT']
    result = QgsVectorFileWriter.writeAsVectorFormatV3(
        layer, str(path), QgsProject.instance().transformContext(), options)
    assert result[0] == QgsVectorFileWriter.NoError, result
    print(f'{path.name:28} {path.stat().st_size / 1024:8.0f} KB')

out = DATA / 'export'
out.mkdir(exist_ok=True)
export(density, out / 'density.gpkg', 'GPKG')
export(density, out / 'density_utm.geojson', 'GeoJSON', crs='EPSG:32638')
export(density, out / 'density.csv', 'CSV')
''')

md(r'''
## 9. ავტომატიზაცია: ფაილი და რუკა თითო რეგიონზე

ერთი ფუნქცია და ციკლი ხელით 12-ჯერ გასამეორებელ სამუშაოს ასრულებს.
''')

code(r'''
def region_report(region_id, region_name):
    where = f'r.id = {int(region_id)}'
    stats = sql(f"""
        SELECT count(DISTINCT h.id),
               round((ST_Area(r.geom::geography) / 1e6)::numeric)
        FROM {SCHEMA}.regions r
        LEFT JOIN {SCHEMA}.hospitals h ON ST_Contains(r.geom, h.geom)
        WHERE {where} GROUP BY r.geom""")[0]
    layer = query_layer(f"""
        SELECT d.id, d.fclass, d.name,
               ST_Multi(ST_CollectionExtract(ST_Intersection(d.geom, r.geom), 2))
                   ::geometry(MultiLineString, 4326) AS geom
        FROM {SCHEMA}.roads d JOIN {SCHEMA}.regions r ON ST_Intersects(d.geom, r.geom)
        WHERE {where}""", f'roads_{region_id}')
    if layer.featureCount():
        export(layer, out / f'roads_region_{int(region_id):02}.gpkg', 'GPKG')
    return region_name, stats[1], stats[0], layer.featureCount()

report = [region_report(i, n) for i, n in sql(f'SELECT id, name FROM {SCHEMA}.regions ORDER BY name')]

print(f"\n{'რეგიონი':38}{'კმ²':>8}{'საავადმყ.':>11}{'გზის ობ.':>10}")
for name, area, hosp, segments in report:
    print(f'{name:38}{float(area):>8,.0f}{hosp:>11}{segments:>10}')
''')

md(r'''
## 10. კავშირის შენახვა QGIS-ში

შენახული კავშირი QGIS-ის **Browser** პანელში ჩანს (`PostGIS → gis_course`). პაროლი აქ **არ** ინახება.
''')

code(r'''
saved = QgsDataSourceUri()
saved.setConnection(PG['host'], PG['port'], PG['database'], '', '')
postgres.saveConnection(postgres.createConnection(saved.uri(False), {}), 'gis_course')
print('gis_course' in postgres.connections())
''')

md(r'''
## სავარჯიშოები

**სავალდებულო (სილაბუსის დავალება):** შეადგინე SQL მოთხოვნები PyQGIS-ით PostGIS სივრცულ მონაცემებზე, გაუკეთე შრეს სიმბოლიზირება, შეცვალე გეომეტრია და საკოორდინატო სისტემა, დააექსპორტე და ავტომატიზაცია გაუკეთე.

1. იპოვე 5 მუნიციპალიტეტი, სადაც ქალაქის მოსახლეობის წილი ყველაზე დიდია.
2. დათვალე თითო რეგიონში მდინარეების სიგრძე კილომეტრებში.
3. იპოვე საავადმყოფოები, რომლებიც მთავარი გზიდან 2 კმ-ზე შორსაა (`NOT EXISTS` + `ST_DWithin`).
4. შექმენი `VIEW` მუნიციპალიტეტების ცენტროიდებით (`ST_PointOnSurface`) და დახატე წერტილები მოსახლეობის მიხედვით.
5. მე-9 ნაწილის ფუნქციას დაამატე თითო რეგიონის PNG რუკა.

## თვითშემოწმება

<details>
<summary>რით განსხვავდება geometry და geography?</summary>

`geometry` სიბრტყეზე ითვლის საკოორდინატო სისტემის ერთეულებში (4326-ში გრადუსებში), `geography` დედამიწის ზედაპირზე და პასუხს მეტრებში აბრუნებს.

</details>

<details>
<summary>რისთვისაა GiST ინდექსი?</summary>

სივრცითი ინდექსი სწრაფად არჩევს კანდიდატებს შემომსაზღვრელი მართკუთხედით, რომ ზუსტი შემოწმება ყველა ობიექტზე არ გახდეს საჭირო.

</details>

<details>
<summary>რით განსხვავდება ST_Transform და ST_SetSRID?</summary>

`ST_Transform` კოორდინატებს გადათვლის, `ST_SetSRID` მხოლოდ ცვლის მითითებას, რომელ სისტემაშია ისინი.

</details>

<details>
<summary>რატომ სჭირდება მოთხოვნის შრეს უნიკალური ველი?</summary>

QGIS ობიექტებს ამ ველით ცნობს; გამეორებული მნიშვნელობებისას მონიშვნა და ატრიბუტები ირევა.

</details>
''')


def lines(text):
    return text.splitlines(keepends=True)


cells = []
for i, (kind, source) in enumerate(CELLS):
    cell = {'cell_type': kind, 'id': f'cell{i:02d}', 'metadata': {}, 'source': lines(source)}
    if kind == 'code':
        cell.update(execution_count=None, outputs=[])
    cells.append(cell)

nb = {'cells': cells, 'nbformat': 4, 'nbformat_minor': 5,
      'metadata': {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'},
                   'language_info': {'name': 'python'}}}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'Programming', 'PyQGIS',
                    'PyQGIS_topics', 'jupyter', 'database_postgis.ipynb')
with open(path, 'w', encoding='utf-8') as fh:
    json.dump(nb, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print(len(cells), 'cells ->', os.path.normpath(path))
