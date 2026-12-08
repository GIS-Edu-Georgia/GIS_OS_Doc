# QGIS — შრის ხელსაწყოები (Layer Tools)

QGIS-ის Processing Toolbox-ში ჯგუფი **Layer tools** მხოლოდ 3 ალგორითმს შეიცავს, თუმცა შრეებთან სამუშაო ხელსაწყოები სხვა ჯგუფებშიცაა (Metadata tools, Vector general, Cartography, Database). ეს გვერდი აერთიანებს მათ ერთ ადგილას.

| ჯგუფი | ალგორითმი | id |
|---|---|---|
| Layer tools | შრეების ინფორმაციის ექსპორტი | `native:exportlayersinformation` |
| Layer tools | ექსპორტი ცხრილში | `native:exporttospreadsheet` |
| Layer tools | შრის ექსტენტი | `native:polygonfromlayerextent` |
| Metadata tools | მეტამონაცემების დაყენება / გადატანა / ექსპორტი | `native:setlayermetadata`, `native:copylayermetadata`, `native:updatelayermetadata`, `native:exportlayermetadata` |
| Vector general | რეპროექცია, გაერთიანება, დაყოფა, კოდირება | `native:reprojectlayer`, `native:mergevectorlayers`, `native:splitvectorlayer`, `native:setlayerencoding` |
| Cartography | სტილის მინიჭება | `native:setlayerstyle` |
| Database | შრეების GeoPackage-ში შეფუთვა | `native:package` |

!!! note "როგორ გავუშვათ მაგალითები"
    კოდი გაუშვი QGIS-ის **Python Console**-ში. მაგალითებში შრეები იქმნება მეხსიერებაში, ამიტომ ფაილების ბილიკები არ გჭირდება. ბილიკები იქ, სადაც საჭიროა, შენს საქაღალდეზე შეცვალე. ბილიკის ნაცვლად შეგიძლია გამოიყენო `QgsProject.instance().mapLayersByName('...')[0]`.

## საწყისი მონაცემები

ყველა მაგალითი ამ ორ შრეს იყენებს:

```python
import processing
from qgis.core import QgsVectorLayer, QgsFeature, QgsGeometry, QgsPointXY, QgsProject

def make_layer(name, wkt_list, crs='EPSG:32638'):
    """ქმნის დროებით პოლიგონურ შრეს ველებით id და name"""
    lyr = QgsVectorLayer(f'Polygon?crs={crs}&field=id:integer&field=name:string', name, 'memory')
    feats = []
    for i, wkt in enumerate(wkt_list, start=1):
        f = QgsFeature(lyr.fields())
        f.setGeometry(QgsGeometry.fromWkt(wkt))
        f.setAttributes([i, f'{name}_{i}'])
        feats.append(f)
    lyr.dataProvider().addFeatures(feats)
    return lyr

parcels = make_layer('parcels', [
    'POLYGON((480000 4610000, 480100 4610000, 480100 4610100, 480000 4610100, 480000 4610000))',
    'POLYGON((480200 4610000, 480300 4610000, 480300 4610100, 480200 4610100, 480200 4610000))',
])
zones = make_layer('zones', [
    'POLYGON((479900 4609900, 480400 4609900, 480400 4610200, 479900 4610200, 479900 4609900))',
])
QgsProject.instance().addMapLayers([parcels, zones])
```

---

## 1. Layer tools

### 1.1 შრეების ინფორმაციის ექსპორტი (Export layer(s) information)

**დანიშნულება:** თითოეული შრისთვის აბრუნებს ერთ ჩანაწერს მეტამონაცემებით. ველები: `name`, `source`, `crs`, `provider`, `file_path`, `layer_name`, `subset`, `abstract`, `attribution`. გეომეტრია — შრის ექსტენტის პოლიგონი.

| პარამეტრი | ტიპი | აღწერა |
|---|---|---|
| `LAYERS` | შრეების სია | შესატანი შრეები (ობიექტები ან სახელები) |
| `OUTPUT` | გამოსავალი | პოლიგონური შრე, თითო ჩანაწერი თითო შრეზე |

```python
res = processing.run('native:exportlayersinformation', {
    'LAYERS': [parcels, zones],
    'OUTPUT': 'memory:layers_info'
})
info = res['OUTPUT']
print([f.name() for f in info.fields()])
for f in info.getFeatures():
    print(f['name'], f['provider'], f['crs'])
QgsProject.instance().addMapLayer(info)
```

### 1.2 ექსპორტი ცხრილში (Export to spreadsheet)

**დანიშნულება:** შრეების ატრიბუტული ცხრილების ექსპორტი `xlsx` ან `ods` ფაილში. თითო შრე ხდება ცალკე ფურცელი.

| პარამეტრი | ტიპი | აღწერა |
|---|---|---|
| `LAYERS` | შრეების სია | შესატანი შრეები |
| `USE_ALIAS` | `True` / `False` | სვეტის სათაურად ველის ალიასი |
| `FORMATTED_VALUES` | `True` / `False` | ფორმატირებული მნიშვნელობები ნედლის ნაცვლად |
| `OVERWRITE` | `True` / `False` | არსებული ფაილის გადაწერა |
| `OUTPUT` | ფაილი | `.xlsx` ან `.ods` |

```python
import os, tempfile
out = os.path.join(tempfile.gettempdir(), 'layers.xlsx')
res = processing.run('native:exporttospreadsheet', {
    'LAYERS': [parcels, zones],
    'USE_ALIAS': True,
    'FORMATTED_VALUES': True,
    'OVERWRITE': True,
    'OUTPUT': out
})
print(res['OUTPUT'], res['OUTPUT_LAYERS'])
```

!!! warning
    `OUTPUT` აქ ფაილია და არა შრე, ამიტომ მიუთითე რეალური `.xlsx` ან `.ods` ბილიკი. შედეგში `OUTPUT_LAYERS` შეიცავს ყველა ფურცელს.

### 1.3 შრის ექსტენტი (Extract layer extent)

**დანიშნულება:** ქმნის პოლიგონს, რომელიც შრის შემომსაზღვრელი ოთხკუთხედია.

| პარამეტრი | ტიპი | აღწერა |
|---|---|---|
| `INPUT` | შრე | შესატანი შრე |
| `ROUND_TO` | რიცხვი | ექსტენტის მნიშვნელობების დამრგვალება (`0` = არ ამრგვალებს) |
| `OUTPUT` | გამოსავალი | პოლიგონური შრე |

```python
res = processing.run('native:polygonfromlayerextent', {
    'INPUT': parcels,
    'ROUND_TO': 0,
    'OUTPUT': 'memory:parcels_extent'
})
ext = res['OUTPUT']
ext.setName('parcels_extent')
QgsProject.instance().addMapLayer(ext)
```

!!! tip
    ძველ კოდში შეიძლება შეგხვდეს `qgis:polygonfromlayerextent`. იგივე ალგორითმია, მაგრამ ახალ კოდში გამოიყენე `native:polygonfromlayerextent`.

---

## 2. Metadata tools

შრის მეტამონაცემები (სათაური, აბსტრაქტი, საკვანძო სიტყვები, კონტაქტი) ინახება QMD ფაილში. ეს ხელსაწყოები საშუალებას გვაძლევს მეტამონაცემები ავტომატურად გადავიტანოთ.

| ალგორითმი | რას აკეთებს |
|---|---|
| `native:exportlayermetadata` | შრის მეტამონაცემებს წერს `.qmd` ფაილში |
| `native:setlayermetadata` | შრეს ანიჭებს მეტამონაცემებს `.qmd` ფაილიდან |
| `native:copylayermetadata` | მეტამონაცემებს ერთი შრიდან მეორეზე აკოპირებს (სრულად ანაცვლებს) |
| `native:updatelayermetadata` | გადააქვს მხოლოდ ის ველები, რომლებიც წყარო შრეში შევსებულია |

```python
import os, tempfile
qmd = os.path.join(tempfile.gettempdir(), 'parcels.qmd')

# 1) მეტამონაცემების ჩაწერა პირველ შრეში
md = parcels.metadata()
md.setTitle('ნაკვეთები')
md.setAbstract('სასწავლო ნაკვეთების შრე')
parcels.setMetadata(md)

# 2) ექსპორტი ფაილში
processing.run('native:exportlayermetadata', {'INPUT': parcels, 'OUTPUT': qmd})

# 3) გადატანა მეორე შრეზე
processing.run('native:copylayermetadata', {'SOURCE': parcels, 'TARGET': zones, 'DEFAULT': False})
print(zones.metadata().title())
```

---

## 3. Vector general

### 3.1 რეპროექცია (Reproject layer)

| პარამეტრი | აღწერა |
|---|---|
| `INPUT` | შესატანი შრე |
| `TARGET_CRS` | სამიზნე CRS, მაგ. `'EPSG:4326'` |
| `OPERATION` | კოორდინატთა ოპერაცია (არასავალდებულო, ავტომატურად შეირჩევა) |
| `OUTPUT` | გამოსავალი |

```python
res = processing.run('native:reprojectlayer', {
    'INPUT': parcels,
    'TARGET_CRS': 'EPSG:4326',
    'OUTPUT': 'memory:parcels_wgs84'
})
print(res['OUTPUT'].crs().authid())
```

### 3.2 შრეების გაერთიანება (Merge vector layers)

აერთიანებს ერთი ტიპის შრეებს. `ADD_SOURCE_FIELDS` ამატებს ველებს `layer` და `path`, რომლებიც აჩვენებს, რომელი შრიდან მოდის ობიექტი.

```python
res = processing.run('native:mergevectorlayers', {
    'LAYERS': [parcels, zones],
    'CRS': parcels.crs(),
    'ADD_SOURCE_FIELDS': True,
    'OUTPUT': 'memory:merged'
})
print(res['OUTPUT'].featureCount())   # 3
```

### 3.3 შრის დაყოფა (Split vector layer)

ყოველი უნიკალური მნიშვნელობისთვის ქმნის ცალკე ფაილს.

`FILE_TYPE` არის ფორმატების სიის ინდექსი: `0` = GeoPackage, `1` = Shapefile, `11` = GeoJSON (სრული სია: `processing.algorithmHelp('native:splitvectorlayer')`).

```python
import os, tempfile
folder = os.path.join(tempfile.gettempdir(), 'split_out')
os.makedirs(folder, exist_ok=True)
res = processing.run('native:splitvectorlayer', {
    'INPUT': parcels,
    'FIELD': 'name',
    'PREFIX_FIELD': True,
    'FILE_TYPE': 0,
    'OUTPUT': folder
})
print(res['OUTPUT_LAYERS'])
```

!!! note
    ინდექსები შემოწმებულია QGIS 3.44-ზე. სხვა ვერსიაში სია შეიძლება განსხვავდებოდეს.

### 3.4 კოდირების დაყენება (Set layer encoding)

ასწორებს შრის ტექსტის კოდირებას (მაგ. ძველი Shapefile-ის ქართული ტექსტი, რომელიც არასწორად ჩანს). ფაილს არ ცვლის, მხოლოდ `.cpg` ფაილს წერს.

```python
processing.run('native:setlayerencoding', {'INPUT': shp_layer, 'ENCODING': 'UTF-8'})
```

`shp_layer` არის შენი Shapefile-ის შრე, მაგ. `QgsVectorLayer(r'C:\data\old.shp', 'old', 'ogr')`.

---

## 4. სტილი და შეფუთვა

### 4.1 სტილის მინიჭება (Set layer style)

შრეს ანიჭებს სტილს `.qml` ფაილიდან და ცვლის მის გარეგნობას.

```python
import os, tempfile
qml = os.path.join(tempfile.gettempdir(), 'parcels.qml')
parcels.saveNamedStyle(qml)                       # სტილის შენახვა
processing.run('native:setlayerstyle', {'INPUT': zones, 'STYLE': qml})
zones.triggerRepaint()
```

### 4.2 შრეების შეფუთვა GeoPackage-ში (Package layers)

აგროვებს რამდენიმე შრეს ერთ `.gpkg` ფაილში, სურვილისამებრ სტილებითა და მეტამონაცემებით.

| პარამეტრი | აღწერა |
|---|---|
| `LAYERS` | შესატანი შრეები |
| `OUTPUT` | `.gpkg` ფაილი |
| `OVERWRITE` | არსებული ფაილის გადაწერა |
| `SAVE_STYLES` | შრის სტილების შენახვა |
| `SAVE_METADATA` | მეტამონაცემების შენახვა |
| `SELECTED_FEATURES_ONLY` | მხოლოდ მონიშნული ობიექტები |

```python
import os, tempfile
gpkg = os.path.join(tempfile.gettempdir(), 'project_data.gpkg')
res = processing.run('native:package', {
    'LAYERS': [parcels, zones],
    'OUTPUT': gpkg,
    'OVERWRITE': True,
    'SAVE_STYLES': True,
    'SAVE_METADATA': True,
    'SELECTED_FEATURES_ONLY': False
})
print(res['OUTPUT_LAYERS'])
```

---

## 5. რეალური სცენარი — პროექტის ავტომატური დოკუმენტირება

ყველა ღია ვექტორული შრიდან ვაკეთებთ: ინფორმაციის ცხრილს, Excel-ს, ექსტენტებს და ერთ GeoPackage-ს.

```python
import os, tempfile
import processing
from qgis.core import QgsProject, QgsMapLayer, QgsWkbTypes

out_dir = os.path.join(tempfile.gettempdir(), 'project_doc')
os.makedirs(out_dir, exist_ok=True)

# მხოლოდ ვექტორული შრეები, გეომეტრიით
layers = [l for l in QgsProject.instance().mapLayers().values()
          if l.type() == QgsMapLayer.VectorLayer
          and l.geometryType() != QgsWkbTypes.NullGeometry]

# 1. შრეების ინფორმაცია
processing.run('native:exportlayersinformation', {
    'LAYERS': layers,
    'OUTPUT': os.path.join(out_dir, 'layers_info.gpkg')
})

# 2. ატრიბუტების ექსპორტი Excel-ში
processing.run('native:exporttospreadsheet', {
    'LAYERS': layers,
    'USE_ALIAS': True,
    'FORMATTED_VALUES': True,
    'OVERWRITE': True,
    'OUTPUT': os.path.join(out_dir, 'project_data.xlsx')
})

# 3. თითო შრის ექსტენტი
for lyr in layers:
    processing.run('native:polygonfromlayerextent', {
        'INPUT': lyr,
        'ROUND_TO': 0,
        'OUTPUT': os.path.join(out_dir, f'{lyr.name()}_extent.gpkg')
    })

# 4. ყველაფერი ერთ GeoPackage-ში სტილებითურთ
processing.run('native:package', {
    'LAYERS': layers,
    'OUTPUT': os.path.join(out_dir, 'project_package.gpkg'),
    'OVERWRITE': True
})

print('მზადაა:', out_dir)
```

---

## ხშირი შეცდომები

| პრობლემა | მიზეზი | გადაწყვეტა |
|---|---|---|
| `Could not load source layer for INPUT` | შრის სახელი ან ბილიკი არასწორია | გადაეცი შრის ობიექტი, არა სახელი |
| Excel-ის ფაილი არ იქმნება | `OUTPUT`-ში ბილიკი არასწორია ან ფაილი ღიაა Excel-ში | მიუთითე რეალური `.xlsx` ბილიკი და დახურე ფაილი |
| ქართული ტექსტი არასწორად ჩანს | Shapefile-ის კოდირება | `native:setlayerencoding` → `UTF-8` |
| `merge` უშვებს მცდარ შედეგს | შრეები სხვადასხვა CRS-შია | მიუთითე `CRS` პარამეტრი |
| `'str' object has no attribute ...` | `processing.run` აბრუნებს ლექსიკონს | გამოიყენე `res['OUTPUT']` |

!!! tip "ალგორითმის დახმარება"
    ნებისმიერი ალგორითმის პარამეტრები ნახე კონსოლში: `processing.algorithmHelp('native:package')`.
