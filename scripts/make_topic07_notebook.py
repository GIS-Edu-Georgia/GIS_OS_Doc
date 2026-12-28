"""მე-7 თემის notebook-ის აწყობა (უჯრები აქ რედაქტირდება).

გაშვება:  python3 scripts/make_topic07_notebook.py
შედეგებიანი ვერსიისთვის შემდეგ (QGIS + jupyterlab + folium გარემოში):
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
# ვექტორული ობიექტების გაერთიანება PyQGIS-ით, ვიზუალიზაცია Folium-ით

**თემა VII** · გეოსაინფორმაციო სისტემების პროგრამირება

OpenStreetMap-ში ერთი გზა ან მდინარე ასობით მოკლე მონაკვეთადაა დაშლილი. ამ notebook-ში ვპასუხობთ კითხვებს:

1. რამდენ ნაწილადაა დაშლილი საერთაშორისო მნიშვნელობის გზა **ს 1** და როგორ გავაერთიანოთ?
2. რას აკეთებს სხვადასხვა ხერხი და რით განსხვავდება ისინი?
3. რა ვქნათ, თუ ხაზის ბოლოებს შორის პატარა **ნაპრალია**?
4. როგორ გავაერთიანოთ პოლიგონები (მუნიციპალიტეტები → რეგიონები) და ატრიბუტები?
5. როგორ გავაერთიანოთ ორი შრე ერთ შრედ?

| ხერხი | რას აკეთებს | ხაზები იკვრება? |
|---|---|---|
| `native:collect` | ობიექტებს ერთ multipart გეომეტრიად აგროვებს | არა |
| `native:dissolve` | ველის მიხედვით აერთიანებს (GEOS union) | ყოველთვის არა |
| `native:mergelines` / `mergeLines()` | შეხებულ ბოლოებს გრძელ ხაზებად კრავს | დიახ |
| `native:snapgeometries` | ახლოს მდებარე წვეროებს ერთმანეთზე „მიაკრავს“ | ამზადებს შესაკრავად |
| `native:aggregate` | ჯგუფავს და ატრიბუტებს აჯამებს | პარამეტრზეა დამოკიდებული |
| `native:mergevectorlayers` | რამდენიმე **შრეს** ერთ შრედ აქცევს | არა |

```mermaid
flowchart LR
    A[მოკლე მონაკვეთები] --> B{ბოლოები ემთხვევა?}
    B -->|არა| C[snapgeometries]
    B -->|დიახ| D[დაჯგუფება ველით]
    C --> D
    D --> E[mergeLines]
    E --> F[გრძელი ხაზები]
    F --> G[Folium რუკა]
```
''')

md(r'''
## მონაცემების წყაროები

| მონაცემი | წყარო | ბმული |
|---|---|---|
| მოსახლეობა (მუნიციპალიტეტები, რეგიონები) | **პირველწყარო: საქართველოს სტატისტიკის ეროვნული სამსახური (საქსტატი)**, 2024 წლის მოსახლეობის აღწერა (14.11.2024) | [ცხრილი (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [აღწერის საბოლოო შედეგები (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| საზღვრები, გზები, მდინარეები | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), 2026-10-13-ის ამონაწერი | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| საბაზო რუკა | OpenStreetMap-ის ფილები (მხოლოდ ფონი) | [openstreetmap.org](https://www.openstreetmap.org/) |

საზღვრები დამუშავებულია სასწავლოდ: აფხაზეთი და შიდა ქართლი საქართველოს ტერიტორიის შემადგენელი ნაწილებია.

**დოკუმენტაცია:** [Folium](https://python-visualization.github.io/folium/), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing ალგორითმები](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**ინსტალაცია:** [Jupyter Notebook-ისა და QGIS plugin-ის დაყენება](installation.md).
''')

md(r'''
## გარემოს მომზადება

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/GIS-Edu-Georgia/GIS_OS_Doc/main?labpath=docs/Programming/PyQGIS/PyQGIS_topics/jupyter/merge_features_folium.ipynb) — ინსტალაციის გარეშე, ბრაუზერში.

ან საკუთარ კომპიუტერზე; აირჩიე ერთ-ერთი გარემო.

### ა) ცალკე JupyterLab (რეკომენდებულია)

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab folium
~/qgis-jupyter/bin/jupyter lab
```

Windows-ზე გახსენი **OSGeo4W Shell** და გაუშვი `python -m pip install jupyterlab folium`, შემდეგ `python -m jupyterlab`.

### ბ) QGIS-ის Notebook plugin

`Plugins → Manage and Install Plugins → Notebook` (OpenGeos). folium QGIS-ის Python-ში უნდა იყოს დაყენებული.

plugin-ის პანელი რუკას ვერ აჩვენებს (მხოლოდ ტექსტს), ამიტომ `show_map()` რუკას HTML ფაილად ინახავს და ბრაუზერში ხსნის. Folium-ის HTML-ში tooltip და შრეების გადამრთველიც მუშაობს.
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
    condacolab.install(dependencies={'qgis': '3.44.*', 'folium': '*', 'branca': '*'})
''')

code(r'''
import os
import sys
import csv
import json
import zipfile
import urllib.request
from pathlib import Path

from qgis.core import QgsApplication

# QGIS-ის შიგნით QgsApplication უკვე არსებობს, ცალკე Jupyter-ში კი ჩვენ ვქმნით
if QgsApplication.instance() is None:
    os.environ['QT_QPA_PLATFORM'] = 'offscreen'
    qgs = QgsApplication([], False)
    qgs.initQgis()

sys.path.append(os.path.join(QgsApplication.pkgDataPath(), 'python', 'plugins'))
import processing
from processing.core.Processing import Processing
Processing.initialize()

from qgis.core import (
    Qgis, QgsVectorLayer, QgsFeature, QgsGeometry, QgsField, QgsProject, QgsPointXY,
    QgsCoordinateReferenceSystem, QgsCoordinateTransform, QgsFeatureRequest,
    QgsVectorFileWriter, NULL,
)
from qgis.PyQt.QtCore import QMetaType

print('QGIS', Qgis.QGIS_VERSION)
''')

md(r'''
## მონაცემები

| შრე / ფაილი | შინაარსი | წყარო |
|---|---|---|
| `roads` | `motorway`, `trunk`, `primary`, `secondary`; ველები `name`, `ref` | OpenStreetMap |
| `rivers` | მდინარეები (`waterway=river`) | OpenStreetMap |
| `municipalities` | 64 მუნიციპალიტეტი, რომლებზეც საქსტატის მონაცემია; ველი `region` | OpenStreetMap |
| `regions` | საქართველოს რეგიონები სრული ტერიტორიით, აფხაზეთის ჩათვლით | OpenStreetMap |
| `geostat_population_2024.csv` | მოსახლეობა მუნიციპალიტეტებად | საქსტატი, 2024 |
| `geostat_regions_2024.csv` | მოსახლეობა რეგიონებად | საქსტატი, 2024 |

© OpenStreetMap contributors (ODbL). საქსტატის აღწერა ოკუპირებულ ტერიტორიებს (აფხაზეთი და შიდა ქართლის ნაწილი) ვერ მოიცავს; ეს ტერიტორიები საქართველოს ნაწილია და რუკაზე ჩანს.
''')

code(r'''
URL = 'https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_07/topic07_data.zip'
DATA = Path.home() / 'qgis_topic07'
DATA.mkdir(exist_ok=True)

if not (DATA / 'topic07.gpkg').exists():
    archive = DATA / 'topic07_data.zip'
    local = Path('../../sample_data/topic_07') / archive.name
    if local.exists():      # რეპოზიტორიის ასლში (მაგ. Binder) ფაილი უკვე გვაქვს
        import shutil
        shutil.copy(local, archive)
    else:
        urllib.request.urlretrieve(URL, archive)
    with zipfile.ZipFile(archive) as z:
        z.extractall(DATA)

UTM = 'EPSG:32638'

def run(algorithm, **params):
    """processing ალგორითმის გაშვება დროებითი (memory) შედეგით."""
    params.setdefault('OUTPUT', 'memory:')
    return processing.run(algorithm, params)['OUTPUT']

def load(name):
    layer = QgsVectorLayer(f"{DATA / 'topic07.gpkg'}|layername={name}", name, 'ogr')
    assert layer.isValid(), name
    # სიგრძეებისა და მანძილებისთვის ყველაფერი მეტრულ სისტემაში გადაგვაქვს
    return run('native:reprojectlayer', INPUT=layer, TARGET_CRS=UTM)

roads, rivers, mun = load('roads'), load('rivers'), load('municipalities')
all_regions = load('regions')

def parts(layer):
    """რამდენი ცალკეული ხაზისგან შედგება შრე."""
    return sum(len(f.geometry().asGeometryCollection()) for f in layer.getFeatures())

def km(layer):
    return sum(f.geometry().length() for f in layer.getFeatures()) / 1000

for layer, title in ((roads, 'გზები'), (rivers, 'მდინარეები')):
    print(f'{title:12} ობიექტი {layer.featureCount():6}  სიგრძე {km(layer):8,.0f} კმ')
''')

md(r'''
## Folium: რუკის დამხმარე ფუნქციები

Folium Python-დან Leaflet რუკას ქმნის. რუკა ჩვეულებრივი HTML-ია, ამიტომ კურსორზე გამოსული ინფორმაცია (tooltip) Python-ის გარეშეც მუშაობს.

- `to_geojson()` შრეს GeoJSON-ად აქცევს (WGS 84);
- `add_lines()` ხაზების შრეს ამატებს; `random_colors=True` თითო ნაწილს სხვა ფერს აძლევს;
- `show_map()` Jupyter-ში რუკას აჩვენებს, QGIS-ში კი ბრაუზერში ხსნის.
''')

code(r'''
import folium
from itertools import cycle

WGS = QgsCoordinateReferenceSystem('EPSG:4326')
TO_WGS = QgsCoordinateTransform(QgsCoordinateReferenceSystem(UTM), WGS, QgsProject.instance())

def to_geojson(layer, fields=(), tolerance=60, explode=False):
    """tolerance — გამარტივება მეტრებში (მხოლოდ საჩვენებლად); explode — ნაწილები ცალ-ცალკე."""
    features = []
    for f in layer.getFeatures():
        geoms = f.geometry().asGeometryCollection() if explode else [f.geometry()]
        for part in geoms:
            geom = QgsGeometry(part).simplify(tolerance)
            if geom.isEmpty():
                continue
            geom.transform(TO_WGS)
            # QGIS-ის NULL JSON-ში ვერ გადავა
            props = {n: None if f[n] == NULL else f[n] for n in fields}
            features.append({'type': 'Feature', 'properties': props,
                             'geometry': json.loads(geom.asJson(5))})
    for i, feature in enumerate(features):
        feature['id'] = str(i)
    return {'type': 'FeatureCollection', 'features': features}

def new_map(center=(42.0, 43.5), zoom=7):
    return folium.Map(location=center, zoom_start=zoom, height=520)

COLORS = ['#e41a1c', '#377eb8', '#4daf4a', '#984ea3', '#ff7f00', '#00a6a6']

def add_lines(m, layer, name, color='#d7301f', fields=(), random_colors=False, weight=3):
    data = to_geojson(layer, fields, explode=random_colors)
    palette = cycle(COLORS)
    by_id = {f['id']: next(palette) for f in data['features']}
    folium.GeoJson(
        data, name=name,
        style_function=lambda ft: {'color': by_id[ft['id']] if random_colors else color,
                                   'weight': weight},
        tooltip=folium.GeoJsonTooltip(fields=list(fields)) if fields else None,
    ).add_to(m)

def show_map(m, filename='map.html'):
    folium.LayerControl().add_to(m)
    try:
        get_ipython()                      # მხოლოდ Jupyter-ში არსებობს
    except NameError:                      # QGIS-ის Notebook plugin ან კონსოლი
        import webbrowser
        path = DATA / filename
        m.save(str(path))
        webbrowser.open(path.as_uri())
        print('რუკა შენახულია:', path)
    else:
        from IPython.display import display
        display(m)
''')

md(r'''
## 1. პრობლემა: ერთი გზა, ასობით მონაკვეთი

`ref` ველში გზის ნომერია. ამოვარჩიოთ **ს 1** და დავთვალოთ.
''')

code(r'''
def select(layer, expression):
    return layer.materialize(QgsFeatureRequest().setFilterExpression(expression))

s1 = select(roads, "\"ref\" = 'ს 1'")
lengths = sorted(f.geometry().length() for f in s1.getFeatures())

print(f'ობიექტი: {s1.featureCount()}')
print(f'ჯამური სიგრძე: {km(s1):,.0f} კმ')
print(f'ტიპური (მედიანური) მონაკვეთი: {lengths[len(lengths) // 2]:,.0f} მ')
''')

md(r'''
რუკაზე თითო მონაკვეთი სხვა ფერისაა (მიახლოებით შეიყვანე, რომ დაინახო).
''')

code(r'''
m = new_map((42.0, 43.9), 9)
add_lines(m, s1, 'ს 1: საწყისი მონაკვეთები', random_colors=True, fields=('name',), weight=4)
show_map(m, 's1_segments.html')
''')

md(r'''
## 2. ოთხი ხერხი და მათი განსხვავება

ერთსა და იმავე მონაცემს ოთხნაირად ვაერთიანებთ და ვადარებთ: რამდენი ობიექტი და რამდენი **ნაწილი** მივიღეთ.
''')

code(r'''
collected = run('native:collect', INPUT=s1, FIELD=['ref'])
dissolved = run('native:dissolve', INPUT=s1, FIELD=['ref'])
merged = run('native:mergelines', INPUT=collected)
# იგივე გეომეტრიის მეთოდით: ჯერ ვაგროვებთ, შემდეგ ვკრავთ
by_hand = QgsGeometry.collectGeometry([f.geometry() for f in s1.getFeatures()]).mergeLines()

print(f"{'ხერხი':22}{'ობიექტი':>9}{'ნაწილი':>9}{'კმ':>9}")
for title, layer in (('საწყისი', s1), ('native:collect', collected),
                     ('native:dissolve', dissolved), ('native:mergelines', merged)):
    print(f'{title:22}{layer.featureCount():>9}{parts(layer):>9}{km(layer):>9,.1f}')
print(f"{'mergeLines()':22}{1:>9}{len(by_hand.asGeometryCollection()):>9}{by_hand.length()/1000:>9,.1f}")
''')

md(r'''
- `collect` მხოლოდ „ერთ ყუთში აწყობს“: ობიექტი ერთია, ნაწილი კი იმდენივე.
- `dissolve` გეომეტრიებს აერთიანებს, მაგრამ მონაკვეთების შეკვრა მისი მოვალეობა არ არის.
- `mergelines` შეხებულ ბოლოებს კრავს.

**რატომ არ ხდება ერთი ხაზი?** ხაზი ვერ შეიკვრება იქ, სადაც სამი ან მეტი მონაკვეთი ხვდება (განშტოება), და იქ, სადაც გზა ორ სავალ ნაწილადაა გაყოფილი. ორივე სავალი ნაწილის გამო სიგრძეც ფაქტობრივ მარშრუტზე მეტია.
''')

code(r'''
m = new_map((42.0, 43.9), 9)
add_lines(m, merged, 'ს 1: შეკრული', random_colors=True, weight=4)
show_map(m, 's1_merged.html')
''')

md(r'''
### ყველა გზა ერთდროულად: დაჯგუფება `ref`-ით

`native:collect`-ით ვაჯგუფებთ ნომრის მიხედვით, შემდეგ `native:mergelines` თითო ჯგუფს ცალკე კრავს. გზები ნომრის გარეშე ამოვიღოთ, თორემ ყველა ერთ ჯგუფად იქცევა.
''')

code(r'''
numbered = select(roads, '"ref" IS NOT NULL')
grouped = run('native:collect', INPUT=numbered, FIELD=['ref'])
network = run('native:mergelines', INPUT=grouped)

print(f'მონაკვეთი {numbered.featureCount():,} → გზა {network.featureCount()} (ნაწილი {parts(network):,})')

longest = sorted(network.getFeatures(), key=lambda f: f.geometry().length(), reverse=True)[:6]
for f in longest:
    print(f"  {f['ref']:8} {f.geometry().length()/1000:7,.0f} კმ")
''')

md(r'''
## 3. ნაპრალები: რა ხდება, თუ ბოლოები არ ემთხვევა

ხელით გაციფრულ მონაცემებში ბოლოები ხშირად რამდენიმე მეტრითაა დაშორებული. ჯერ პატარა მაგალითზე ვნახოთ: ორი ხაზი, მათ შორის 20 მ.
''')

code(r'''
def line_layer(*lines):
    layer = QgsVectorLayer(f'LineString?crs={UTM}', 'demo', 'memory')
    features = []
    for points in lines:
        f = QgsFeature()
        f.setGeometry(QgsGeometry.fromPolylineXY([QgsPointXY(x, y) for x, y in points]))
        features.append(f)
    layer.dataProvider().addFeatures(features)
    return layer

def snap_and_merge(layer, tolerance):
    if tolerance:
        # BEHAVIOR=0: წვეროები მიეკრას, საჭიროებისას ახალი წვეროც დაემატოს
        layer = run('native:snapgeometries', INPUT=layer, REFERENCE_LAYER=layer,
                    TOLERANCE=tolerance, BEHAVIOR=0)
    return run('native:mergelines', INPUT=run('native:collect', INPUT=layer, FIELD=[]))

demo = line_layer([(500000, 4650000), (500500, 4650000)],
                  [(500520, 4650000), (501000, 4650000)])

for tolerance in (0, 10, 30):
    print(f'tolerance={tolerance:>2} მ  →  ნაწილი: {parts(snap_and_merge(demo, tolerance))}')
''')

md(r'''
ტოლერანტობა ნაპრალზე დიდი უნდა იყოს, მაგრამ არა ისეთი, რომ სხვადასხვა ობიექტი ერთმანეთს მიეკრას. ახლა ნამდვილ მონაცემზე: **რიონი**.
''')

code(r'''
rioni = select(rivers, "\"name\" = 'რიონი'")
print(f'საწყისი: ობიექტი {rioni.featureCount()}, სიგრძე {km(rioni):,.0f} კმ')

for tolerance in (0, 5, 50):
    result = snap_and_merge(rioni, tolerance)
    print(f'tolerance={tolerance:>2} მ  →  ნაწილი {parts(result):>2}, სიგრძე {km(result):,.1f} კმ')

rioni_merged = snap_and_merge(rioni, 0)
m = new_map((42.3, 42.6), 8)
add_lines(m, rioni_merged, 'რიონი: შეკრული', random_colors=True, weight=4)
show_map(m, 'rioni.html')
''')

md(r'''
### ყველა მდინარე სახელის მიხედვით
''')

code(r'''
named = select(rivers, '"name" IS NOT NULL')
by_name = run('native:mergelines', INPUT=run('native:collect', INPUT=named, FIELD=['name']))

print(f'მონაკვეთი {named.featureCount():,} → მდინარე {by_name.featureCount()}')
for f in sorted(by_name.getFeatures(), key=lambda f: f.geometry().length(), reverse=True)[:8]:
    print(f"  {f['name']:20} {f.geometry().length()/1000:6,.0f} კმ")
''')

md(r'''
> ერთი სახელი შეიძლება რამდენიმე **სხვადასხვა** მდინარეს ერქვას. სახელით დაჯგუფება მათ ერთად აგროვებს; ზუსტი ანალიზისთვის უნიკალური იდენტიფიკატორი სჯობს. სიგრძე მხოლოდ საქართველოს კონტურის შიგნითაა დათვლილი.
''')

md(r'''
## 4. ატრიბუტების გაერთიანება: `native:aggregate`

გეომეტრიის შეერთებისას ატრიბუტებიც უნდა შევაჯამოთ. `aggregate`-ში თითო გამომავალ ველს აქვს გამოსახულება (`input`) და შეჯამების ხერხი (`aggregate`).
''')

code(r'''
def agg(name, expression, how, kind=QMetaType.Type.Double):
    return {'name': name, 'input': expression, 'aggregate': how, 'type': kind,
            'length': 0, 'precision': 0, 'delimiter': ', '}

summary = run('native:aggregate', INPUT=numbered, GROUP_BY='"ref"', AGGREGATES=[
    agg('ref', '"ref"', 'first_value', QMetaType.Type.QString),
    agg('segments', '"ref"', 'count', QMetaType.Type.Int),
    agg('length_km', '$length / 1000', 'sum'),
])

for f in sorted(summary.getFeatures(), key=lambda f: f['segments'], reverse=True)[:6]:
    print(f"  {f['ref']:8} მონაკვეთი {f['segments']:>5}  სიგრძე {f['length_km']:7,.0f} კმ")
''')

md(r'''
## 5. პოლიგონების გაერთიანება: მუნიციპალიტეტები → რეგიონები

ჯერ საქსტატის ცხრილს ვუერთებთ, შემდეგ `aggregate`-ით რეგიონის მიხედვით ვაჯამებთ. შედეგს საქსტატის რეგიონულ ცხრილს ვადარებთ. შიდა ქართლის და მცხეთა-მთიანეთის ციფრები ოკუპირებული ნაწილების მოსახლეობას არ შეიცავს.
''')

code(r'''
with open(DATA / 'geostat_population_2024.csv', encoding='utf-8') as f:
    population = {row['name']: int(row['total']) for row in csv.DictReader(f)}
with open(DATA / 'geostat_regions_2024.csv', encoding='utf-8') as f:
    official = {row['region']: int(row['total']) for row in csv.DictReader(f)}

mun = run('native:fixgeometries', INPUT=mun)
mun.dataProvider().addAttributes([QgsField('total', QMetaType.Type.Int)])
mun.updateFields()
index = mun.fields().indexOf('total')
mun.dataProvider().changeAttributeValues({f.id(): {index: population[f['name']]} for f in mun.getFeatures()})

regions = run('native:aggregate', INPUT=mun, GROUP_BY='"region"', AGGREGATES=[
    agg('region', '"region"', 'first_value', QMetaType.Type.QString),
    agg('municipalities', '"name"', 'count', QMetaType.Type.Int),
    agg('total', '"total"', 'sum', QMetaType.Type.Int),
])

print(f"{'რეგიონი':34}{'ერთეული':>8}{'ჩვენი ჯამი':>13}{'საქსტატი':>11}")
for f in sorted(regions.getFeatures(), key=lambda f: f['total'], reverse=True):
    ok = '✓' if f['total'] == official[f['region']] else '✗'
    print(f"{f['region']:34}{f['municipalities']:>8}{f['total']:>13,}{official[f['region']]:>11,} {ok}")
''')

code(r'''
# რუკაზე რეგიონების ოფიციალურ საზღვრებს ვიღებთ: მუნიციპალიტეტებიდან აგებულ პოლიგონში
# ოკუპირებული ტერიტორია ხვრელად დარჩებოდა. ჯამებს სახელით ვუერთებთ.
totals = {f['region']: (f['total'], f['municipalities']) for f in regions.getFeatures()}
data = to_geojson(all_regions, ('region',), tolerance=300)
for feature in data['features']:
    total, count = totals.get(feature['properties']['region'], (None, None))
    feature['properties'].update(
        total=total, people=f'{total:,}' if total else 'მონაცემი არ არის',
        count=count or '—')
# თბილისი სხვებზე ბევრად დიდია, ამიტომ ფერების კლასებს ხელით ვირჩევთ
BREAKS = [100_000, 250_000, 350_000, 600_000]
PALETTE = ['#ffffb2', '#fecc5c', '#fd8d3c', '#f03b20', '#bd0026']
LABELS = ['< 100 ათასი', '100 – 250 ათასი', '250 – 350 ათასი', '350 – 600 ათასი', '≥ 600 ათასი']

def color(value):
    if value is None:                  # მონაცემი არ არის
        return '#bdbdbd'
    return PALETTE[sum(value >= b for b in BREAKS)]

m = new_map()
folium.GeoJson(
    data, name='რეგიონები',
    style_function=lambda ft: {'fillColor': color(ft['properties']['total']),
                               'fillOpacity': 0.75, 'color': '#333', 'weight': 1.5},
    highlight_function=lambda ft: {'weight': 4},
    tooltip=folium.GeoJsonTooltip(fields=['region', 'people', 'count'],
                                  aliases=['რეგიონი', 'მოსახლეობა', 'მუნიციპალიტეტები'],
                                  ),
).add_to(m)
rows = ''.join(f'<div><span style="display:inline-block;width:14px;height:14px;'
               f'background:{c};margin-right:6px"></span>{t}</div>' for t, c in zip(LABELS + ['მონაცემი არ არის'], PALETTE + ['#bdbdbd']))
m.get_root().html.add_child(folium.Element(
    '<div style="position:absolute;bottom:24px;left:12px;z-index:1000;background:white;'
    f'padding:8px 10px;border-radius:6px;font:13px sans-serif"><b>მოსახლეობა (2024)</b>{rows}</div>'))
show_map(m, 'regions.html')
''')

md(r'''
## 6. შრეების გაერთიანება: `native:mergevectorlayers`

აქამდე ერთი შრის ობიექტებს ვაერთიანებდით. ახლა **ორ შრეს** ვაქცევთ ერთად. ველები, რომლებიც მხოლოდ ერთ შრეშია, მეორის ობიექტებში `NULL` იქნება; ემატება ველები `layer` და `path`.
''')

code(r'''
highways = select(roads, "\"fclass\" = 'motorway'")
highways.setName('motorway')
big_rivers = select(rivers, "\"name\" IN ('რიონი', 'მტკვარი', 'ალაზანი', 'იორი')")
big_rivers.setName('rivers')

both = run('native:mergevectorlayers', LAYERS=[highways, big_rivers], CRS=UTM)

print('ველები:', [f.name() for f in both.fields()])
print(f'{highways.featureCount()} + {big_rivers.featureCount()} = {both.featureCount()}')

m = new_map()
add_lines(m, select(both, "\"layer\" = 'motorway'"), 'ავტომაგისტრალი', color='#d7301f')
add_lines(m, select(both, "\"layer\" = 'rivers'"), 'დიდი მდინარეები', color='#2171b5', fields=('name',))
show_map(m, 'merged_layers.html')
''')

md(r'''
## შედეგის შენახვა
''')

code(r'''
def save(layer, name):
    options = QgsVectorFileWriter.SaveVectorOptions()
    options.driverName = 'GPKG'
    options.layerName = name
    path = DATA / 'results.gpkg'
    if path.exists():
        options.actionOnExistingFile = QgsVectorFileWriter.CreateOrOverwriteLayer
    result = QgsVectorFileWriter.writeAsVectorFormatV3(
        layer, str(path), QgsProject.instance().transformContext(), options)
    assert result[0] == QgsVectorFileWriter.NoError, result
    print('შენახულია:', name)

for layer, name in ((network, 'roads_merged'), (by_name, 'rivers_merged'), (regions, 'regions')):
    save(layer, name)

# QGIS-ში გაშვებისას შედეგი პროექტშიც დავამატოთ
if 'iface' in globals():
    QgsProject.instance().addMapLayer(
        QgsVectorLayer(f"{DATA / 'results.gpkg'}|layername=regions", 'რეგიონები', 'ogr'))
''')

md(r'''
## სავარჯიშოები

**სავალდებულო (სილაბუსის დავალება):** გააერთიანე დაშლილი ხაზობრივი ობიექტი.

1. გააერთიანე გზა `ს 2` და შეადარე ნაწილების რაოდენობა გაერთიანებამდე და შემდეგ.
2. აირჩიე სხვა მდინარე და მოსინჯე ტოლერანტობა 0, 10, 100 მ. რა შეიცვალა?
3. `native:aggregate`-ით დათვალე გზების სიგრძე `fclass`-ის მიხედვით.
4. გააერთიანე აღმოსავლეთ საქართველოს რეგიონები ერთ პოლიგონად და აჩვენე Folium რუკაზე.
5. `native:mergevectorlayers`-ით შეაერთე `trunk` და `primary` გზები, შემდეგ შეკარი `ref`-ის მიხედვით.

## თვითშემოწმება

<details>
<summary>რით განსხვავდება native:collect და native:mergelines?</summary>

`collect` ობიექტებს ერთ multipart გეომეტრიად აგროვებს, ნაწილები უცვლელია. `mergelines` შეხებულ ბოლოებს ერთ ხაზად კრავს.

</details>

<details>
<summary>რატომ შეიძლება შეკრული გზა მაინც რამდენიმე ნაწილისგან შედგებოდეს?</summary>

განშტოების წერტილში ხაზი ვერ გრძელდება ცალსახად; ასევე ხელს უშლის ნაპრალები და გაყოფილი სავალი ნაწილები.

</details>

<details>
<summary>რას აკეთებს snapgeometries-ის TOLERANCE?</summary>

განსაზღვრავს, რა მანძილზე მდებარე წვეროები მიეკრას ერთმანეთს. ზედმეტად დიდი მნიშვნელობა გეომეტრიას ამახინჯებს.

</details>

<details>
<summary>რით განსხვავდება mergevectorlayers და dissolve?</summary>

პირველი შრეებს აწყობს ერთად და ობიექტებს უცვლელად ტოვებს, მეორე კი ერთი შრის ობიექტების გეომეტრიებს აერთიანებს.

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
                    'PyQGIS_topics', 'jupyter', 'merge_features_folium.ipynb')
with open(path, 'w', encoding='utf-8') as fh:
    json.dump(nb, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print(len(cells), 'cells ->', os.path.normpath(path))
