"""მე-6 თემის notebook-ის აწყობა (უჯრები აქ რედაქტირდება).

გაშვება:  python3 scripts/make_topic06_notebook.py
შედეგებიანი ვერსიისთვის შემდეგ (QGIS + jupyterlab + ipyleaflet გარემოში):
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
# ბუფერი, Dissolve და ამოჭრა PyQGIS-ით, ვიზუალიზაცია ipyleaflet-ით

**თემა VI** · გეოსაინფორმაციო სისტემების პროგრამირება

ამ notebook-ში ვპასუხობთ კონკრეტულ კითხვებს საქართველოს მონაცემებით:

1. სად არის მოსახლეობა ყველაზე მჭიდროდ? (საქსტატის 2024 წლის აღწერა)
2. თითოეული მუნიციპალიტეტის ფართობის რა ნაწილია მთავარი გზიდან 5 კმ-ში?
3. როგორ აიგება მდინარის დამცავი ზოლი და როგორ ამოიჭრება პოლიგონიდან?
4. სად ცხოვრობს ბევრი სოფლის მოსახლე, მაგრამ საავადმყოფო შორსაა?

გეომეტრიის ყველა ოპერაცია **PyQGIS**-ით სრულდება, რუკა კი **ipyleaflet**-ით იხატება.

| ოპერაცია | რას აკეთებს | PyQGIS |
|---|---|---|
| ბუფერი (Buffer) | ობიექტის გარშემო მოცემული მანძილის ზონა | `geometry.buffer()`, `native:buffer` |
| შერწყმა (Dissolve) | გადამფარავი ან მეზობელი გეომეტრიების გაერთიანება | `native:dissolve`, `unaryUnion()` |
| ამოჭრა (Clip) | მხოლოდ ნიღბის შიგნით მოხვედრილი ნაწილი | `native:clip`, `intersection()` |
| გამოკლება (Difference) | პოლიგონს აკლდება მეორე პოლიგონი | `native:difference`, `difference()` |

```mermaid
flowchart LR
    A[ხაზები ან წერტილები] --> B[ბუფერი მეტრებში]
    B --> C[Dissolve]
    C --> D{რა გვინდა?}
    D -->|ზონა შიგნით| E[Clip / intersection]
    D -->|ზონის გარეთ| F[Difference]
    E --> G[ფართობის წილი]
    F --> G
    G --> H[ipyleaflet რუკა]
```
''')

md(r'''
## მონაცემების წყაროები

| მონაცემი | წყარო | ბმული |
|---|---|---|
| მოსახლეობა (მუნიციპალიტეტები, რეგიონები) | **პირველწყარო: საქართველოს სტატისტიკის ეროვნული სამსახური (საქსტატი)**, 2024 წლის მოსახლეობის აღწერა (14.11.2024) | [ცხრილი (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [აღწერის საბოლოო შედეგები (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| საზღვრები, გზები, მდინარეები, საავადმყოფოები | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), 2026-10-13-ის ამონაწერი | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |
| საბაზო რუკა | OpenStreetMap-ის ფილები (მხოლოდ ფონი) | [openstreetmap.org](https://www.openstreetmap.org/) |

საზღვრები დამუშავებულია სასწავლოდ: აფხაზეთი და შიდა ქართლი საქართველოს ტერიტორიის შემადგენელი ნაწილებია.

**დოკუმენტაცია:** [ipyleaflet](https://ipyleaflet.readthedocs.io), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing ალგორითმები](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**ინსტალაცია:** [Jupyter Notebook-ისა და QGIS plugin-ის დაყენება](installation.md).
''')

md(r'''
## გარემოს მომზადება

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/GIS-Edu-Georgia/GIS_OS_Doc/main?labpath=docs/Programming/PyQGIS/PyQGIS_topics/jupyter/buffer_dissolve_clip_ipyleaflet.ipynb) — ინსტალაციის გარეშე, ბრაუზერში.

ან საკუთარ კომპიუტერზე; აირჩიე ერთ-ერთი გარემო.

### ა) ცალკე JupyterLab (რეკომენდებულია)

ვირტუალური გარემო, რომელიც QGIS-ის Python-ს ხედავს (Linux):

```bash
python3 -m venv --system-site-packages ~/qgis-jupyter
~/qgis-jupyter/bin/pip install jupyterlab ipyleaflet
~/qgis-jupyter/bin/jupyter lab
```

Windows-ზე გახსენი **OSGeo4W Shell** და გაუშვი `python -m pip install jupyterlab ipyleaflet`, შემდეგ `python -m jupyterlab`.

### ბ) QGIS-ის Notebook plugin

`Plugins → Manage and Install Plugins → Notebook` (OpenGeos). ipyleaflet QGIS-ის Python-ში უნდა იყოს დაყენებული (Windows: OSGeo4W Shell, `python -m pip install ipyleaflet`).

plugin-ის პანელი ინტერაქტიულ რუკას **ვერ აჩვენებს** (მხოლოდ ტექსტს). ამიტომ ქვემოთ აღწერილი `show_map()` ფუნქცია რუკას HTML ფაილად ინახავს და ბრაუზერში ხსნის. ასეთ HTML-ში რუკა იზუმება და შრეები ირთვება, მაგრამ კურსორზე გამოჩენილი ინფორმაცია არ მუშაობს (მას ცოცხალი Jupyter სჭირდება).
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
    condacolab.install(dependencies={'qgis': '3.44.*', 'ipyleaflet': '*'})
''')

code(r'''
import os
import sys
import json
import zipfile
import urllib.request
from pathlib import Path

# QGIS-ის შიგნით QgsApplication უკვე არსებობს, ცალკე Jupyter-ში კი ჩვენ ვქმნით
from qgis.core import QgsApplication

if QgsApplication.instance() is None:
    os.environ['QT_QPA_PLATFORM'] = 'offscreen'   # ფანჯრის გარეშე
    qgs = QgsApplication([], False)
    qgs.initQgis()

sys.path.append(os.path.join(QgsApplication.pkgDataPath(), 'python', 'plugins'))
import processing
from processing.core.Processing import Processing
Processing.initialize()

from qgis.core import (
    Qgis, QgsVectorLayer, QgsFeature, QgsGeometry, QgsField, QgsProject,
    QgsCoordinateReferenceSystem, QgsCoordinateTransform, QgsJsonExporter,
    QgsFeatureRequest, QgsVectorFileWriter, NULL,
)
from qgis.PyQt.QtCore import QMetaType

print('QGIS', Qgis.QGIS_VERSION)
''')

md(r'''
## მონაცემები

| შრე | შინაარსი | წყარო |
|---|---|---|
| `municipalities` | 64 მუნიციპალიტეტი, რომლებზეც საქსტატის მონაცემია (თბილისი ერთ ერთეულად) | OpenStreetMap |
| `regions` | საქართველოს რეგიონები სრული ტერიტორიით, აფხაზეთის ჩათვლით | OpenStreetMap |
| `no_data` | ტერიტორია, რომელზეც საქსტატის მონაცემი არ არის (რუკაზე ნაცრისფერი) | OpenStreetMap |
| `roads` | `motorway`, `trunk`, `primary` გზები | OpenStreetMap |
| `rivers` | მდინარეები (`waterway=river`) | OpenStreetMap |
| `hospitals` | საავადმყოფოები | OpenStreetMap |
| `geostat_population_2024.csv` | მოსახლეობა: სულ, ქალაქი, სოფელი | საქსტატი, 2024 წლის აღწერა |

საქსტატის აღწერა **ოკუპირებულ ტერიტორიებს** (აფხაზეთი და შიდა ქართლის ნაწილი) ვერ მოიცავს. ეს ტერიტორიები საქართველოს ნაწილია და რუკაზე ჩანს, მაგრამ აღნიშნულია, რომ მონაცემი არ არის.
© OpenStreetMap contributors (ODbL).
''')

code(r'''
URL = 'https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_06/topic06_data.zip'
DATA = Path.home() / 'qgis_topic06'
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

def load(name):
    layer = QgsVectorLayer(f"{DATA / 'topic06.gpkg'}|layername={name}", name, 'ogr')
    assert layer.isValid(), name
    return layer

municipalities, regions, no_data, roads, rivers, hospitals = [load(n) for n in
    ('municipalities', 'regions', 'no_data', 'roads', 'rivers', 'hospitals')]

for layer in (municipalities, regions, roads, rivers, hospitals):
    print(f'{layer.name():15} {layer.featureCount():5}  {layer.crs().authid()}')
''')

md(r'''
## რატომ გვჭირდება მეტრული კოორდინატთა სისტემა

მონაცემები **EPSG:4326**-შია, სადაც ერთეული გრადუსია. ბუფერი `5000` ამ სისტემაში 5000 გრადუსი იქნებოდა.
ამიტომ გამოთვლამდე შრეებს **UTM 38N (EPSG:32638)**-ზე გადავაპროექტებთ, რუკისთვის კი ისევ 4326-ზე დავაბრუნებთ.
''')

code(r'''
UTM = 'EPSG:32638'

def run(algorithm, **params):
    """processing ალგორითმის გაშვება დროებითი (memory) შედეგით."""
    params.setdefault('OUTPUT', 'memory:')
    return processing.run(algorithm, params)['OUTPUT']

def to_utm(layer):
    return run('native:reprojectlayer', INPUT=layer, TARGET_CRS=UTM)

mun = run('native:fixgeometries', INPUT=to_utm(municipalities))
roads_m, rivers_m, hosp_m = to_utm(roads), to_utm(rivers), to_utm(hospitals)
regions_m = run('native:fixgeometries', INPUT=to_utm(regions))

def total_km2(layer):
    return sum(f.geometry().area() for f in layer.getFeatures()) / 1e6

print(f'ქვეყნის ფართობი         : {total_km2(regions_m):,.0f} კმ²')
print(f'საიდანაც მონაცემი გვაქვს: {total_km2(mun):,.0f} კმ²')
''')

md(r'''
## საქსტატის ცხრილის მიერთება

ცხრილსა და რუკას საერთო ველი აქვს: მუნიციპალიტეტის სახელი `name`. ცხრილს ლექსიკონად ვკითხულობთ, შემდეგ კი ახალ ველებს ვავსებთ.
''')

code(r'''
import csv

with open(DATA / 'geostat_population_2024.csv', encoding='utf-8') as f:
    stat = {row['name']: row for row in csv.DictReader(f)}

def add_fields(layer, *names):
    new = [QgsField(n, QMetaType.Type.Double) for n in names if layer.fields().indexOf(n) == -1]
    layer.dataProvider().addAttributes(new)
    layer.updateFields()

def set_values(layer, func):
    """func(feature) -> {ველი: მნიშვნელობა} ყველა ობიექტისთვის."""
    changes = {f.id(): {layer.fields().indexOf(k): v for k, v in func(f).items()}
               for f in layer.getFeatures()}
    layer.dataProvider().changeAttributeValues(changes)

def population(f):
    row = stat[f['name']]
    area = f.geometry().area() / 1e6
    return {'total': float(row['total']), 'rural': float(row['rural']),
            'area_km2': round(area, 1), 'density': round(float(row['total']) / area, 1)}

add_fields(mun, 'total', 'rural', 'area_km2', 'density')
set_values(mun, population)

top = sorted(mun.getFeatures(), key=lambda f: f['density'], reverse=True)[:5]
for f in top:
    print(f"{f['name']:32} {f['total']:>10,.0f}  {f['density']:>8,.1f} კაცი/კმ²")
''')

md(r'''
ქართული სახელების შეუსაბამობა ასეთი მიერთების ყველაზე ხშირი შეცდომაა. შეამოწმე, რომ ყველა ჩანაწერმა იპოვა წყვილი:
''')

code(r'''
names = {f['name'] for f in mun.getFeatures()}
print('ცხრილში, მაგრამ რუკაზე არა:', set(stat) - names)
print('რუკაზე, მაგრამ ცხრილში არა:', names - set(stat))
print(f"ჯამური მოსახლეობა: {sum(f['total'] for f in mun.getFeatures()):,.0f}")
''')

md(r'''
## ipyleaflet: რუკის დამხმარე ფუნქციები

ipyleaflet GeoJSON-ს ელოდება WGS 84-ში. სამი პატარა ფუნქცია:

- `to_geojson()` შრეს GeoJSON ლექსიკონად აქცევს (ზონებს ამარტივებს, რომ რუკა მსუბუქი იყოს);
- `choropleth()` ფერავს პოლიგონებს რიცხვითი ველის მიხედვით;
- `show_map()` Jupyter-ში რუკას უჯრის ქვეშ აჩვენებს, QGIS-ში კი HTML ფაილად ხსნის.
''')

code(r'''
import ipyleaflet as L
from ipywidgets import HTML, Layout

WGS = QgsCoordinateReferenceSystem('EPSG:4326')

def to_geojson(layer, fields=(), tolerance=150):
    """tolerance — გამარტივება მეტრებში (მხოლოდ საჩვენებლად)."""
    transform = QgsCoordinateTransform(layer.crs(), WGS, QgsProject.instance())
    exporter = QgsJsonExporter()
    exporter.setIncludeAttributes(False)
    features = []
    for f in layer.getFeatures():
        geom = QgsGeometry(f.geometry())
        if tolerance:
            geom = geom.simplify(tolerance)
        if geom.isEmpty():
            continue
        geom.transform(transform)
        # QGIS-ის NULL JSON-ში ვერ გადავა, ამიტომ None-ად ვაქცევთ
        props = {name: None if f[name] == NULL else f[name] for name in fields}
        features.append({'type': 'Feature', 'properties': props,
                         'geometry': json.loads(geom.asJson(5))})
    return {'type': 'FeatureCollection', 'features': features}

def new_map(center=(42.0, 43.5), zoom=7):
    m = L.Map(center=center, zoom=zoom, scroll_wheel_zoom=True,
              basemap=L.basemaps.OpenStreetMap.Mapnik, layout=Layout(height='520px'))
    m.add(L.LayersControl(position='topright'))
    return m

def add(m, layer, name, color, fields=(), fill=0.35, weight=1, tolerance=150):
    m.add(L.GeoJSON(data=to_geojson(layer, fields, tolerance), name=name,
                    style={'color': color, 'weight': weight,
                           'fillColor': color, 'fillOpacity': fill}))

PALETTE = ['#ffffb2', '#fecc5c', '#fd8d3c', '#f03b20', '#bd0026']

def choropleth(m, layer, field, breaks, title, unit=''):
    """breaks — 4 ზღვარი; კლასები ხუთია."""
    def color(value):
        return PALETTE[sum(value >= b for b in breaks)]

    # ტერიტორია მონაცემის გარეშე: ნაცრისფერი, რომ რუკა სრული იყოს
    m.add(L.GeoJSON(data=to_geojson(no_data, ('name',), tolerance=300), name='მონაცემი არ არის',
                    style={'color': 'white', 'weight': 1, 'fillColor': '#bdbdbd', 'fillOpacity': 0.8}))
    data = to_geojson(layer, ('name', field), tolerance=300)
    geo = L.GeoJSON(data=data, name=title,
                    style={'color': 'white', 'weight': 1, 'fillOpacity': 0.8},
                    hover_style={'weight': 3, 'color': '#333'},
                    style_callback=lambda ft: {'fillColor': color(ft['properties'][field])})
    info = HTML('მიიტანე კურსორი მუნიციპალიტეტზე')

    def on_hover(feature, **kwargs):
        p = feature['properties']
        info.value = f"<b>{p['name']}</b><br>{title}: {p[field]:,.1f} {unit}"

    geo.on_hover(on_hover)
    m.add(geo)
    m.add(L.WidgetControl(widget=info, position='bottomleft'))
    labels = [f'&lt; {breaks[0]:g}'] + [f'{a:g} – {b:g}' for a, b in zip(breaks, breaks[1:])] + [f'≥ {breaks[-1]:g}']
    # LegendControl-ის ნაცვლად საკუთარი HTML: კლასების რიგი ყველგან შენარჩუნდება
    rows = ''.join(f'<div><span style="display:inline-block;width:14px;height:14px;'
                   f'background:{c};margin-right:6px"></span>{t}</div>'
                   for t, c in zip(labels + ['მონაცემი არ არის'], PALETTE + ['#bdbdbd']))
    legend = HTML(f'<div style="padding:4px 8px"><b>{title}</b>{rows}</div>')
    m.add(L.WidgetControl(widget=legend, position='bottomright'))

def show_map(m, filename='map.html'):
    try:
        get_ipython()                      # მხოლოდ Jupyter-ში არსებობს
    except NameError:                      # QGIS-ის Notebook plugin ან კონსოლი
        import webbrowser
        from ipywidgets.embed import embed_minimal_html
        path = DATA / filename
        embed_minimal_html(str(path), views=[m], title=filename)
        webbrowser.open(path.as_uri())
        print('რუკა შენახულია:', path)
    else:
        from IPython.display import display
        display(m)
''')

md(r'''
### რუკა 1 — მოსახლეობის სიმჭიდროვე (საქსტატი 2024)
''')

code(r'''
m = new_map()
choropleth(m, mun, 'density', [20, 40, 80, 300], 'სიმჭიდროვე', 'კაცი/კმ²')
show_map(m, 'density.html')
''')

md(r'''
## 1. ბუფერი: ერთი ობიექტი და მთელი შრე

`geometry.buffer(distance, segments)`: `distance` მეტრებშია (რადგან შრე UTM-შია), `segments` კი მეოთხედწრეში მონაკვეთების რაოდენობაა.
''')

code(r'''
named = [f for f in roads_m.getFeatures() if f['name']]
road = max(named, key=lambda f: f.geometry().length())
geom = road.geometry()

for segments in (1, 5, 25):
    buf = geom.buffer(1000, segments)
    print(f'segments={segments:>2}  ფართობი={buf.area()/1e6:7.3f} კმ²  '
          f'წვეროები={sum(1 for _ in buf.vertices())}')

print(f"გზის მონაკვეთი: {road['name']}, სიგრძე {geom.length()/1000:.1f} კმ")
''')

md(r'''
ბოლოების ფორმასაც ვმართავთ: `Qgis.EndCapStyle.Round` (ნაგულისხმევი), `Flat`, `Square`.
''')

code(r'''
for cap in (Qgis.EndCapStyle.Round, Qgis.EndCapStyle.Flat, Qgis.EndCapStyle.Square):
    buf = geom.buffer(1000, 8, cap, Qgis.JoinStyle.Round, 2)
    print(f'{cap.name:7} {buf.area()/1e6:.3f} კმ²')
''')

md(r'''
### Processing: მთელი შრის ბუფერი და Dissolve

`native:buffer` მთელ შრეს ერთი ბრძანებით ამუშავებს. პარამეტრი `DISSOLVE`:

- `False` — ყველა ხაზს თავისი ზონა აქვს და ზონები ერთმანეთს **ფარავს**, ამიტომ ფართობების ჯამი მცდარია;
- `True` — ზონები ერთ გეომეტრიად **შეერწყმება**.
''')

code(r'''
BUF = 5000   # 5 კმ
params = dict(INPUT=roads_m, DISTANCE=BUF, SEGMENTS=5, END_CAP_STYLE=0, JOIN_STYLE=0, MITER_LIMIT=2)

separate = run('native:buffer', DISSOLVE=False, **params)
merged = run('native:buffer', DISSOLVE=True, **params)

print(f'Dissolve=False: {separate.featureCount():5} ობიექტი, ფართობების ჯამი {total_km2(separate):10,.0f} კმ²')
print(f'Dissolve=True : {merged.featureCount():5} ობიექტი, ფართობი          {total_km2(merged):10,.0f} კმ²')
''')

md(r'''
პირველი რიცხვი საქართველოს ფართობზე მეტიც კია: ერთი და იგივე ტერიტორია ბევრჯერ დაითვალა. **ფართობის დათვლამდე ყოველთვის გააკეთე Dissolve.**

## 2. Dissolve: სამი ხერხი

1. `native:dissolve` — შრეზე, შესაძლოა ველის მიხედვითაც;
2. `QgsGeometry.unaryUnion()` — გეომეტრიების სიაზე;
3. `DISSOLVE=True` — ბუფერის შიგნით (ზემოთ).
''')

code(r'''
by_class = run('native:dissolve', INPUT=roads_m, FIELD=['fclass'])
for f in by_class.getFeatures():
    print(f"{f['fclass']:10} {f.geometry().length()/1000:8,.0f} კმ")

union = QgsGeometry.unaryUnion([f.geometry() for f in separate.getFeatures()])
print(f'unaryUnion-ის ფართობი: {union.area()/1e6:,.0f} კმ²')
''')

md(r'''
`FIELD=['fclass']` ნიშნავს: ერთნაირი მნიშვნელობის მქონე ობიექტები ერთად შეერწყას. ცარიელი `FIELD=[]` ყველაფერს ერთ ობიექტად აქცევს.

## 3. ამოჭრა: Clip და intersection

ბუფერი საზღვარს გარეთაც გადის. **Clip** მხოლოდ ნიღბის შიგნით მოხვედრილ ნაწილს ტოვებს. ნიღაბი აქ ყველა რეგიონის ერთობლიობაა, ანუ მთელი ქვეყანა.
''')

code(r'''
country = run('native:dissolve', INPUT=regions_m, FIELD=[])
zone = run('native:clip', INPUT=merged, OVERLAY=country)

print(f'ბუფერი საზღვრამდე : {total_km2(merged):8,.0f} კმ²')
print(f'ამოჭრის შემდეგ    : {total_km2(zone):8,.0f} კმ²')
print(f'ქვეყნის წილი       : {total_km2(zone)/total_km2(country):.1%}')
''')

md(r'''
### რუკა 2 — გზიდან 5 კმ-იანი ზონა
''')

code(r'''
m = new_map()
add(m, country, 'ქვეყანა', '#666', fill=0.05)
add(m, zone, 'გზიდან 5 კმ', '#d95f02', fill=0.4, weight=0, tolerance=300)
add(m, by_class, 'გზები', '#222', fields=('fclass',), weight=1, tolerance=200)
show_map(m, 'roads_5km.html')
''')

md(r'''
### თითო მუნიციპალიტეტის წილი

„მთავარი გზა“ აქ მხოლოდ `motorway`, `trunk` და `primary` კლასებია, ამიტომ 0% ნიშნავს, რომ მუნიციპალიტეტამდე ასეთი გზა 5 კმ-ზე ახლოს არ გადის (შიდა გზები არსებობს).

აქ `clip`-ის გეომეტრიული ანალოგი `intersection()` გამოგვადგება: თითო პოლიგონის გადაკვეთა ზონასთან.
''')

code(r'''
def share_inside(layer, zone_geom, field):
    add_fields(layer, field)
    set_values(layer, lambda f: {field: round(
        100 * f.geometry().intersection(zone_geom).area() / f.geometry().area(), 1)})

zone_geom = next(zone.getFeatures()).geometry()
share_inside(mun, zone_geom, 'road_pct')

ranked = sorted(mun.getFeatures(), key=lambda f: f['road_pct'])
print('გზიდან ყველაზე მოშორებული:')
for f in ranked[:8]:
    print(f"  {f['name']:32} {f['road_pct']:5.1f} %   მოსახლეობა {f['total']:>8,.0f}")
''')

code(r'''
m = new_map()
choropleth(m, mun, 'road_pct', [25, 50, 70, 90], 'გზიდან 5 კმ-ში', '%')
show_map(m, 'road_share.html')
''')

md(r'''
## 4. მდინარის დამცავი ზოლი: Clip და Difference

ავირჩიოთ ერთი მუნიციპალიტეტი და მისი მდინარეების გარშემო 500 მ-იანი ზოლი ავაგოთ. შემდეგ ეს ზოლი პოლიგონიდან **ამოვჭრათ**.

> 500 მ აქ სასწავლო მანძილია. რეალურ პროექტში დამცავი ზოლის სიგანე კანონმდებლობიდან უნდა აიღო.
''')

code(r'''
NAME = 'თელავის მუნიციპალიტეტი'
district = mun.materialize(QgsFeatureRequest().setFilterExpression(f"\"name\" = '{NAME}'"))

# ჯერ მდინარეები ამოვჭრათ (სწრაფია), შემდეგ ავაგოთ ბუფერი და ისევ ამოვჭრათ
local_rivers = run('native:clip', INPUT=rivers_m, OVERLAY=district)
strip = run('native:buffer', INPUT=local_rivers, DISTANCE=500, SEGMENTS=5,
            END_CAP_STYLE=0, JOIN_STYLE=0, MITER_LIMIT=2, DISSOLVE=True)
strip = run('native:clip', INPUT=strip, OVERLAY=district)
rest = run('native:difference', INPUT=district, OVERLAY=strip)

a, b, c = total_km2(district), total_km2(strip), total_km2(rest)
print(f'მუნიციპალიტეტი : {a:8.1f} კმ²')
print(f'დამცავი ზოლი   : {b:8.1f} კმ²  ({b/a:.1%})')
print(f'დანარჩენი      : {c:8.1f} კმ²')
print(f'შემოწმება      : ზოლი + დანარჩენი = {b + c:.1f}')
''')

code(r'''
g = next(district.getFeatures()).geometry().centroid()
g.transform(QgsCoordinateTransform(QgsCoordinateReferenceSystem(UTM), WGS, QgsProject.instance()))
center = (g.asPoint().y(), g.asPoint().x())

m = new_map(center=center, zoom=10)
add(m, rest, 'დანარჩენი ტერიტორია', '#4daf4a', fill=0.25, tolerance=30)
add(m, strip, 'დამცავი ზოლი 500 მ', '#377eb8', fill=0.55, weight=0, tolerance=30)
add(m, local_rivers, 'მდინარეები', '#08306b', weight=2, tolerance=30)
show_map(m, 'river_strip.html')
''')

md(r'''
## 5. საავადმყოფოდან 10 კმ: სად არის „ცარიელი“ ადგილები

ვაერთიანებთ სამივე ოპერაციას: **ბუფერი → Dissolve → ამოჭრა**. შედეგს საქსტატის სოფლის მოსახლეობას ვადარებთ.
''')

code(r'''
reach = run('native:buffer', INPUT=hosp_m, DISTANCE=10000, SEGMENTS=16,
            END_CAP_STYLE=0, JOIN_STYLE=0, MITER_LIMIT=2, DISSOLVE=True)
reach = run('native:clip', INPUT=reach, OVERLAY=country)
reach_geom = next(reach.getFeatures()).geometry()

share_inside(mun, reach_geom, 'hosp_pct')

def priority(f):
    # უხეში შეფასება: სოფლის მოსახლეობა x დაუფარავი ფართობის წილი
    return {'gap': round(f['rural'] * (100 - f['hosp_pct']) / 100)}

add_fields(mun, 'gap')
set_values(mun, priority)

print(f"{'მუნიციპალიტეტი':32}{'სოფლად':>10}{'დაფარვა':>10}{'შეფასება':>11}")
for f in sorted(mun.getFeatures(), key=lambda f: f['gap'], reverse=True)[:10]:
    print(f"{f['name']:32}{f['rural']:>10,.0f}{f['hosp_pct']:>9.1f}%{f['gap']:>11,.0f}")
''')

md(r'''
> **როგორ წავიკითხოთ შედეგი**
>
> - ბუფერი **სწორხაზოვან** მანძილს ზომავს, გზით კი მანძილი უფრო დიდია, განსაკუთრებით მთაში;
> - შეფასება გულისხმობს, რომ სოფლის მოსახლეობა ტერიტორიაზე თანაბრადაა განაწილებული;
> - OSM-ში ყველა საავადმყოფო შეიძლება არ იყოს აღნიშნული.
> 
> ეს სასწავლო შეფასებაა და არა დაგეგმვის დასკვნა.
''')

code(r'''
m = new_map()
choropleth(m, mun, 'hosp_pct', [25, 50, 70, 90], 'საავადმყოფოდან 10 კმ-ში', '%')
add(m, reach, '10 კმ ზონა', '#1b9e77', fill=0.15, weight=1, tolerance=300)
m.add(L.GeoJSON(data=to_geojson(hosp_m, ('name',), tolerance=0), name='საავადმყოფოები',
                point_style={'radius': 3, 'color': '#08306b', 'fillColor': '#2171b5',
                             'fillOpacity': 0.9, 'weight': 1}))
show_map(m, 'hospitals.html')
''')

md(r'''
## შედეგის შენახვა

GeoPackage-ში შენახული შრე QGIS-ში პირდაპირ იხსნება.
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

for layer, name in ((mun, 'municipalities_stats'), (zone, 'roads_5km'),
                    (strip, 'river_strip'), (reach, 'hospitals_10km')):
    save(layer, name)

# QGIS-ში გაშვებისას შედეგი პროექტშიც დავამატოთ
if 'iface' in globals():
    QgsProject.instance().addMapLayer(
        QgsVectorLayer(f"{DATA / 'results.gpkg'}|layername=municipalities_stats", 'სტატისტიკა', 'ogr'))
''')

md(r'''
## სავარჯიშოები

**სავალდებულო (სილაბუსის დავალება):** ხაზობრივი ობიექტისთვის ააგე ბუფერული ზონა, შეარწყი და ამოჭერი პოლიგონური ობიექტიდან.

1. შეცვალე `BUF` 2 კმ-ით და 10 კმ-ით. როგორ იცვლება ქვეყნის დაფარული წილი?
2. მე-4 ნაწილი გაიმეორე შენთვის საინტერესო მუნიციპალიტეტისთვის და 300 მ ზოლით.
3. მე-3 ნაწილში გზების ნაცვლად გამოიყენე მდინარეები და იპოვე, რომელ მუნიციპალიტეტშია მდინარიდან 1 კმ-ში ტერიტორიის ყველაზე დიდი წილი.
4. ააგე რგოლები საავადმყოფოების გარშემო (5, 10, 20 კმ) `native:multiringconstantbuffer`-ით ან `difference()`-ით.
5. საქსტატის ცხრილიდან გამოთვალე ქალაქის მოსახლეობის წილი და ააგე ახალი choropleth რუკა (CSV-ში არის ველი `urban`).

## თვითშემოწმება

<details>
<summary>რატომ ვერ ავაგებთ 500 მეტრიან ბუფერს EPSG:4326 შრეზე?</summary>

ამ სისტემაში ერთეული გრადუსია. შრე ჯერ მეტრულ სისტემაზე (მაგ. EPSG:32638) უნდა გადაპროექტდეს.

</details>

<details>
<summary>რას ცვლის DISSOLVE=True?</summary>

გადამფარავი ზონები ერთ გეომეტრიად ერწყმება, ამიტომ ფართობი ორჯერ აღარ ითვლება.

</details>

<details>
<summary>რით განსხვავდება Clip და Difference?</summary>

Clip ტოვებს ნიღბის **შიგნით** მოხვედრილ ნაწილს, Difference კი ნიღბის **გარეთ** დარჩენილს.

</details>

<details>
<summary>რით განსხვავდება native:clip და native:intersection?</summary>

`clip` ინარჩუნებს მხოლოდ საწყისი შრის ატრიბუტებს, `intersection` კი ორივე შრისას.

</details>

<details>
<summary>რატომ არ აჩვენებს QGIS-ის Notebook plugin ipyleaflet რუკას?</summary>

პანელი მხოლოდ ტექსტურ გამოტანას ხატავს, ინტერაქტიული widget-ები კი ბრაუზერის გარემოს საჭიროებს.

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
                    'PyQGIS_topics', 'jupyter', 'buffer_dissolve_clip_ipyleaflet.ipynb')
with open(path, 'w', encoding='utf-8') as fh:
    json.dump(nb, fh, ensure_ascii=False, indent=1)
    fh.write('\n')
print(len(cells), 'cells ->', os.path.normpath(path))
