# მონაცემთა შერჩევა, ფილტრაცია და აგრეგაცია

ეს თემა პასუხობს სამ კითხვას: **როგორ ვიპოვოთ საჭირო ობიექტები**, **როგორ დავთვალოთ და შევაჯამოთ ისინი** და **როგორ შევინახოთ დაწერილი გამოსახულება**, რომ მეორედ აღარ დაგვჭირდეს მისი თავიდან წერა. ყველა მაგალითი აგებულია OpenStreetMap-ის (OSM) საქართველოს მონაცემებზე.

??? abstract "თემის შინაარსი"
    1. [მონაცემები და მომზადება](#data)
    2. [გამოსახულების (expression) სინტაქსი](#syntax)
    3. [მონიშვნა QGIS-ის ინტერფეისში](#gui)
    4. [ატრიბუტული მონიშვნა PyQGIS-ით](#attribute)
    5. [სივრცითი მონიშვნა](#spatial)
    6. [აგრეგაცია](#aggregation)
    7. [გამოსახულების შენახვა და ხელახლა გამოყენება](#saving)
    8. [სავარჯიშოები](#exercises)
    9. [თვითშემოწმების ტესტი](#tests)
    10. [AI-ს გამოყენება](#ai)

```mermaid
flowchart TD
    Q{რა გინდათ?} -->|ობიექტების მონიშვნა რუკაზე| S[selectByExpression / selectbylocation]
    Q -->|კოდში ობიექტებზე გავლა| R[getFeatures + QgsFeatureRequest]
    Q -->|შრეში დროებით მხოლოდ ნაწილის ჩვენება| F[setSubsetString]
    Q -->|ახალი შრე ან ფაილი| P[extractbyexpression / extractbylocation]
    Q -->|რაოდენობა, ჯამი, საშუალო| A[aggregate, სტატისტიკა, ვირტუალური შრე]
```

---

## 1. მონაცემები და მომზადება { #data }

ჩამოტვირთეთ [`topic03_osm.zip`](../sample_data/topic_03/topic03_osm.zip) (3 MB) და გახსენით, მაგალითად, საქაღალდეში `C:/Users/Public/Documents/topic03/`. შიგნით ერთი GeoPackage-ია ხუთი შრით (EPSG:4326):

| შრე | გეომეტრია | ობიექტები | მთავარი ველები | დაფარვა |
|-----|-----------|-----------|----------------|---------|
| `places` | წერტილი | 5104 | `fclass`, `population`, `name` | საქართველო |
| `admin` | პოლიგონი | 89 | `fclass` (`admin_level4` – რეგიონი, `admin_level6` – მუნიციპალიტეტი), `name` | საქართველო |
| `pois` | წერტილი | 7478 | `fclass` (cafe, pharmacy, hotel...), `name` | ბათუმი |
| `roads` | ხაზი | 11739 | `fclass`, `name`, `maxspeed`, `oneway`, `bridge`, `tunnel` | ბათუმი |
| `buildings` | პოლიგონი | 3877 | `type`, `name` | ბათუმის ცენტრი |

მონაცემები © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), [Geofabrik](https://download.geofabrik.de/europe/georgia.html)-ის 2026-10-13-ის ამონაწერი. ახალ ამონაწერში რაოდენობები განსხვავებული იქნება.

!!! warning "OSM მონაცემი „ნედლია“"
    OSM მოხალისეების მიერ იქმნება: ზოგ ობიექტს სახელი არ აქვს (`NULL`), `maxspeed = 0` და `population = 0` ნიშნავს **„უცნობია“** და არა ნულს. შერჩევისა და საშუალოს დათვლისას ეს აუცილებლად გაითვალისწინეთ.

### შრეების ჩატვირთვა

ეს კოდი გაუშვით **პირველად** (**Plugins → Python Console**, ++ctrl+alt+p++). დანარჩენი მაგალითები მასში შექმნილ ცვლადებს იყენებს.

```py title="load_layers.py" linenums="1"
from qgis.core import *
from qgis.PyQt.QtCore import QVariant
import processing

gpkg = r'C:/Users/Public/Documents/topic03/topic03_osm.gpkg'
project = QgsProject.instance()

def load(name):
    """აბრუნებს პროექტის შრეს; თუ არ არის, ტვირთავს GeoPackage-იდან."""
    found = project.mapLayersByName(name)
    if found:
        return found[0]
    layer = QgsVectorLayer(f'{gpkg}|layername={name}', name, 'ogr')
    if not layer.isValid():
        raise ValueError(f'შრე ვერ ჩაიტვირთა: {name}')
    project.addMapLayer(layer)
    return layer

admin     = load('admin')
places    = load('places')
roads     = load('roads')
pois      = load('pois')
buildings = load('buildings')

for lyr in (admin, places, roads, pois, buildings):
    print(lyr.name(), lyr.featureCount())
```

### მონაცემის გაცნობა შერჩევამდე

სანამ პირობას დაწერთ, ნახეთ **რა მნიშვნელობებია რეალურად** ველში. „ცარიელი შედეგის“ ყველაზე ხშირი მიზეზი არასწორად ნაგულისხმევი მნიშვნელობაა.

```py title="explore.py" linenums="1"
from collections import Counter

idx = places.fields().lookupField('fclass')
print(sorted(places.uniqueValues(idx)))

# რამდენი ობიექტია თითოეულ კლასში
counts = Counter(f['fclass'] for f in places.getFeatures())
for value, n in counts.most_common():
    print(value, n)
```

შედეგი: `village` 3676, `locality` 669, `hamlet` 556, `suburb` 96, `town` 80, `farm` 10, `city` 8, `region` 7, `national_capital` 2. თბილისი `national_capital`-ია, ამიტომ `"fclass" = 'city'` მას **არ** მოიცავს.

---

## 2. გამოსახულების სინტაქსი { #syntax }

QGIS-ის გამოსახულება ერთი და იგივეა ყველგან: *Select by Expression*-ში, *Field Calculator*-ში, ფილტრში, სიმბოლიკაში, წარწერებში და PyQGIS-ში.

### ბრჭყალები

| ჩანაწერი | რას ნიშნავს | მაგალითი |
|----------|-------------|----------|
| `"..."` ორმაგი | **ველის სახელი** | `"fclass"` |
| `'...'` ერთმაგი | **ტექსტური მნიშვნელობა** | `'village'` |
| ბრჭყალების გარეშე | რიცხვი, ფუნქცია, ლოგიკური მნიშვნელობა | `1000`, `lower()`, `TRUE` |

`"fclass" = "village"` არის შეცდომა: QGIS `village`-ს **ველის სახელად** აღიქვამს.

### ოპერატორები და ფუნქციები

მაგალითები შეამოწმეთ *Select by Expression* ფანჯარაში (კომენტარში მითითებულია შრე).

```sql
-- places
"fclass" = 'town'

"fclass" IN ('city', 'town')

"population" BETWEEN 1000 AND 5000

"name" LIKE 'ახალ%'

"name" ILIKE '%ГОРОД%'

"name" IS NULL

"fclass" = 'village' AND "population" > 3000

"fclass" = 'village' AND NOT ("population" = 0 OR "name" IS NULL)

regexp_match("name", '[ა-ჰ]') = 0

length("name") <= 3

-- roads
"maxspeed" > 0 AND "maxspeed" <= 40

"bridge" = 'T' OR "tunnel" = 'T'

upper("fclass") = 'PRIMARY'

coalesce("name", "ref", 'უსახელო') <> 'უსახელო'
```

| ოპერატორი | დანიშნულება |
|-----------|-------------|
| `=`, `<>`, `>`, `>=`, `<`, `<=` | შედარება |
| `AND`, `OR`, `NOT` | ლოგიკური კავშირი. `AND` სრულდება `OR`-ზე ადრე, ამიტომ გამოიყენეთ ფრჩხილები |
| `IN (...)` | რამდენიმე მნიშვნელობიდან ერთ-ერთი |
| `LIKE` / `ILIKE` | შაბლონი: `%` – ნებისმიერი რაოდენობის სიმბოლო, `_` – ერთი სიმბოლო. `ILIKE` არ არჩევს დიდ-პატარა ასოს |
| `IS NULL` / `IS NOT NULL` | ცარიელი მნიშვნელობა. `"name" = NULL` **არასდროს** მუშაობს |
| `\|\|` | ტექსტების შეერთება: `"fclass" \|\| ': ' \|\| "name"` |

### გეომეტრიის გამოყენება

შრეები გრადუსებშია (EPSG:4326), ამიტომ მეტრებსა და კვადრატულ მეტრებში გაზომვამდე გეომეტრია პროექციულ სისტემაში გადაგვყავს (ბათუმისთვის UTM 37N, `EPSG:32637`):

```sql
-- buildings
area(transform($geometry, @layer_crs, 'EPSG:32637')) > 1000

-- roads
length(transform($geometry, @layer_crs, 'EPSG:32637')) > 500

-- places
x($geometry) < 42 AND "fclass" IN ('city', 'town')
```

!!! note "`$area` და `$length`"
    `$area` და `$length` პროექტის ელიფსოიდის და საზომი ერთეულების პარამეტრებზეა დამოკიდებული (**Project → Properties → General**). `area(transform(...))` ყველგან ერთნაირ შედეგს იძლევა.

### ტიპების შესაბამისობა

`maxspeed` და `population` რიცხვითი ველებია, `bridge` და `oneway` კი ტექსტური (`'T'`, `'F'`, `'B'`). ტექსტად შენახული რიცხვის შესადარებლად გამოიყენეთ `to_int()` ან `to_real()`:

```sql
-- roads
to_string("maxspeed") || ' კმ/სთ' = '60 კმ/სთ'

-- places
to_int("osm_id") % 2 = 0
```

### შეცდომების ამოკითხვა

QGIS-ს გამოსახულებაში **ორი სახის** შეცდომა აქვს: სინტაქსური (parser) და შესრულებისას (evaluation). PyQGIS-ში `selectByExpression` შეცდომაზე **გამონაკლისს არ აგდებს**, უბრალოდ არაფერს მონიშნავს. ამიტომ გამოსახულება წინასწარ შეამოწმეთ:

```py title="check_expression.py" linenums="1"
def check(layer, text):
    """True, თუ გამოსახულება გამართულია და ამ შრეზე სრულდება."""
    expr = QgsExpression(text)
    if expr.hasParserError():
        print('სინტაქსი:', expr.parserErrorString())
        return False

    context = QgsExpressionContext(
        QgsExpressionContextUtils.globalProjectLayerScopes(layer))

    missing = [c for c in expr.referencedColumns()
               if c != QgsFeatureRequest.ALL_ATTRIBUTES
               and layer.fields().lookupField(c) < 0]
    if missing:
        print('ასეთი ველი არ არის:', missing)
        return False

    feature = next(layer.getFeatures(), QgsFeature())
    context.setFeature(feature)
    expr.evaluate(context)
    if expr.hasEvalError():
        print('შესრულება:', expr.evalErrorString())
        return False
    return True

check(places, '"fclass" = \'town\'')      # True
check(places, '"fclass" = "town"')        # ველი town არ არის
check(places, '"fclass" = \'town')        # სინტაქსი: დაუხურავი ბრჭყალი
```

| სიმპტომი | სავარაუდო მიზეზი |
|----------|------------------|
| 0 ობიექტი, შეცდომა არ ჩანს | მნიშვნელობა ორმაგ ბრჭყალშია; რეგისტრი (`'Town'`); ზედმეტი ჰარი |
| `syntax error, unexpected ...` | აკლია ოპერატორი, ფრჩხილი ან ბრჭყალი |
| `Column 'x' not found` | ველის სახელი არასწორია ან სხვა შრეა არჩეული |
| `Cannot convert 'abc' to int` | ტექსტი რიცხვთან ედრება |
| Python-ის `SyntaxError` | Python-ის სტრიქონში ბრჭყალი დაუცველია (იხ. ქვემოთ) |

!!! tip "ბრჭყალები Python-ის სტრიქონში"
    სამივე ჩანაწერი ერთსა და იმავე გამოსახულებას ქმნის. მესამე ყველაზე წასაკითხია:
    ```python
    expr = '"fclass" = \'town\''
    expr = "\"fclass\" = 'town'"
    expr = """ "fclass" = 'town' """
    ```
    თუ მნიშვნელობა ცვლადიდან მოდის, გამოიყენეთ `QgsExpression.quotedColumnRef()` და `QgsExpression.quotedValue()`. ისინი ბრჭყალებს თავად სვამენ და აპოსტროფის შემცველი სახელიც არ აფუჭებს გამოსახულებას:
    ```python
    name = 'ქობულეთი'
    expr = f'{QgsExpression.quotedColumnRef("name")} = {QgsExpression.quotedValue(name)}'
    ```

---

## 3. მონიშვნა QGIS-ის ინტერფეისში { #gui }

კოდის წერამდე იგივე ამოცანა ინტერფეისში სცადეთ: ასე გამოსახულებას დაუყოვნებლივ ამოწმებთ.

| ხელსაწყო | სად არის | როდის გამოვიყენოთ |
|----------|----------|--------------------|
| **Select by Expression** | ატრიბუტული ცხრილი ან **Edit → Select** | რთული პირობა; მარჯვნივ ჩანს ფუნქციის დახმარება და ველის მნიშვნელობები (**All Unique**) |
| **Select by Value** | **Edit → Select → Select Features by Value** (++f3++) | მარტივი ძებნა ფორმით, კოდის გარეშე |
| **Select by Location** | **Vector → Research Tools** | შერჩევა სხვა შრესთან სივრცითი კავშირით |
| **Filter** (Query Builder) | შრეზე მარჯვენა ღილაკი → **Filter** | შრეში მხოლოდ ნაწილის დატოვება (SQL) |
| **Statistics Panel** | **View → Panels → Statistics** (++ctrl+6++) | ველის სტატისტიკა; ჩართეთ **Selected features only** |

**Select by Expression**-ის ღილაკის გვერდით ისრით ირჩევთ რეჟიმს: ახალი მონიშვნა, არსებულზე დამატება, არსებულიდან გამოკლება, არსებულში გაფილტვრა.

**დავალება ინტერფეისში:** მონიშნეთ `pois` შრეში ყველა აფთიაქი (`"fclass" = 'pharmacy'`), შემდეგ Statistics Panel-ში ნახეთ რამდენს აქვს სახელი. შედეგი: 215 აფთიაქი.

---

## 4. ატრიბუტული მონიშვნა PyQGIS-ით { #attribute }

ერთი და იგივე ამოცანა ხუთი გზით. განსხვავება იმაშია, **რა რჩება შედეგად**.

### 4.1 `selectByExpression` – მონიშვნა რუკაზე

```py title="select_by_expression.py" linenums="1"
places.selectByExpression('"fclass" = \'town\'')
print(places.selectedFeatureCount())                      # 80

# არსებულ მონიშვნაზე დამატება
places.selectByExpression('"fclass" = \'city\'', QgsVectorLayer.AddToSelection)
print(places.selectedFeatureCount())                      # 88

# მონიშნულებიდან ამოკლება
places.selectByExpression('"population" < 10000', QgsVectorLayer.RemoveFromSelection)
print(places.selectedFeatureCount())                      # 24

# მონიშნულებში გაფილტვრა
places.selectByExpression('"fclass" = \'town\'', QgsVectorLayer.IntersectSelection)
print(places.selectedFeatureCount())                      # 16

for f in places.selectedFeatures():
    print(f['name'], f['population'])

places.removeSelection()
```

სხვა სასარგებლო მეთოდები: `selectAll()`, `invertSelection()`, `selectByIds([...])`, `selectedFeatureIds()`, `iface.mapCanvas().zoomToSelected(places)`.

### 4.2 `getFeatures` + `QgsFeatureRequest` – ობიექტებზე გავლა მონიშვნის გარეშე

ყველაზე სწრაფი და სუფთა გზაა, როცა მონაცემი მხოლოდ კოდს სჭირდება.

```py title="feature_request.py" linenums="1"
request = (QgsFeatureRequest()
           .setFilterExpression('"fclass" = \'town\' AND "population" > 0')
           .setSubsetOfAttributes(['name', 'population'], places.fields())
           .setFlags(QgsFeatureRequest.NoGeometry)       # გეომეტრია არ გვჭირდება
           .addOrderBy('"population"', ascending=False)
           .setLimit(5))

for f in places.getFeatures(request):
    print(f['name'], f['population'])
```

### 4.3 `setSubsetString` – შრის დროებითი ფილტრი

შრე ისე იქცევა, თითქოს დანარჩენი ობიექტები არ არსებობს. ფაილი არ იცვლება.

```py title="subset_string.py" linenums="1"
roads.setSubsetString("\"fclass\" IN ('primary', 'secondary', 'tertiary')")
print(sum(1 for _ in roads.getFeatures()))                 # 879

roads.setSubsetString('')                                  # ფილტრის მოხსნა
print(roads.featureCount())                                # 11739
```

!!! note "რატომ არა `featureCount()`"
    როცა ერთი GeoPackage-ის რამდენიმე შრეა გახსნილი, ფილტრის შემდეგ `featureCount()`-მა შეიძლება `-1` ან `-2` დააბრუნოს („რაოდენობა უცნობია“). ამ შემთხვევაში ობიექტები `getFeatures()`-ით დათვალეთ.

!!! warning "აქ QGIS-ის გამოსახულება **არ** მუშაობს"
    `setSubsetString` იღებს **მონაცემთა წყაროს SQL-ს** (GeoPackage-ში SQLite, PostGIS-ში PostgreSQL). `ILIKE` SQLite-ში არ არსებობს, `$area` და `regexp_match` კი SQL-ის ფუნქციები არ არის. ყურადღება: GeoPackage-ზე მეთოდი ასეთ პირობაზეც `True`-ს აბრუნებს, შრე კი უბრალოდ **ცარიელდება** (შეცდომა მხოლოდ ჟურნალში ჩანს):
    ```python
    places.setSubsetString("\"name\" ILIKE 'ბათ%'")
    print(len(list(places.getFeatures())))      # 0 – პირობა არ შესრულდა
    places.setSubsetString("lower(\"name\") LIKE 'ბათ%'")
    print(len(list(places.getFeatures())))      # 2
    places.setSubsetString('')
    ```

### 4.4 Processing – ახალი შრე ან მონიშვნა ალგორითმით

```py title="processing_extract.py" linenums="1"
result = processing.run('native:extractbyexpression', {
    'INPUT': roads,
    'EXPRESSION': '"bridge" = \'T\'',
    'OUTPUT': 'memory:bridges',          # პროექტში ასახვისთვის
    'FAIL_OUTPUT': 'memory:other'})      # დანარჩენი ობიექტები

bridges = result['OUTPUT']
print(bridges.featureCount(), result['FAIL_OUTPUT'].featureCount())   # 186 11553
project.addMapLayer(bridges)
```

მარტივი პირობისთვის არსებობს `qgis:selectbyattribute`, სადაც ოპერატორი რიცხვით მიეთითება:

```py title="select_by_attribute.py" linenums="1"
processing.run('qgis:selectbyattribute', {
    'INPUT': pois, 'FIELD': 'fclass',
    'OPERATOR': 0,          # =
    'VALUE': 'cafe',
    'METHOD': 0})           # ახალი მონიშვნა
print(pois.selectedFeatureCount())                         # 338
pois.removeSelection()
```

| `OPERATOR` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| მნიშვნელობა | `=` | `≠` | `>` | `≥` | `<` | `≤` | იწყება | შეიცავს | ცარიელია | არ არის ცარიელი | არ შეიცავს |

| `METHOD` (`selectbyattribute`) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| რეჟიმი | ახალი | დამატება | **გამოკლება** | **არსებულში** |

### 4.5 სუფთა Python

მოსახერხებელია, როცა პირობა გამოსახულებით რთულად იწერება.

```py title="python_filter.py" linenums="1"
def has_georgian(text):
    return any('ა' <= ch <= 'ჰ' for ch in text)

not_georgian = [f for f in places.getFeatures()
                if f['name'] != NULL and not has_georgian(f['name'])]
print(len(not_georgian))                                   # 1059

places.selectByIds([f.id() for f in not_georgian])
places.removeSelection()
```

`NULL` ველი PyQGIS-ში სპეციალური მნიშვნელობაა: შეადარეთ `NULL`-ს, სხვა შემთხვევაში ტექსტის ფუნქცია შეცდომას მოგცემთ.

### შედარება

| მეთოდი | შედეგი | სინტაქსი | როდის |
|--------|--------|----------|-------|
| `selectByExpression` | ყვითლად მონიშნული ობიექტები | QGIS გამოსახულება | ვიზუალური შემოწმება, შემდეგი ხელსაწყოსთვის |
| `getFeatures(request)` | იტერატორი | QGIS გამოსახულება | ანგარიში კოდში |
| `setSubsetString` | შრის ფილტრი | წყაროს SQL | დიდი მონაცემი, პროექტში შესანახი ფილტრი |
| `extractbyexpression` | ახალი შრე | QGIS გამოსახულება | შედეგი ცალკე გჭირდებათ |
| Python | სია | Python | რთული ლოგიკა |

### შედეგის შენახვა ფაილად

```py title="save_selection.py" linenums="1"
places.selectByExpression('"fclass" IN (\'city\', \'national_capital\')')

options = QgsVectorFileWriter.SaveVectorOptions()
options.driverName = 'GPKG'
options.layerName = 'cities'
options.onlySelectedFeatures = True

error = QgsVectorFileWriter.writeAsVectorFormatV3(
    places, gpkg.replace('.gpkg', '_cities.gpkg'),
    project.transformContext(), options)
print(error[0] == QgsVectorFileWriter.NoError)             # True
places.removeSelection()

# მონიშვნის გარეშე: ახალი დროებითი შრე მოთხოვნიდან
cities = places.materialize(
    QgsFeatureRequest().setFilterExpression('"fclass" = \'city\''))
print(cities.featureCount())                               # 8
```

---

## 5. სივრცითი მონიშვნა { #spatial }

სივრცითი მონიშვნა ობიექტებს **მდებარეობის** მიხედვით ირჩევს: „რომელი დასახლებებია აჭარაში“, „რომელი კაფეებია გზიდან 50 მეტრში“.

### 5.1 `native:selectbylocation`

```py title="select_by_location.py" linenums="1"
# „ნიღაბი“: აჭარის პოლიგონი
admin.selectByExpression(
    '"fclass" = \'admin_level4\' AND "name" = \'აჭარის ავტონომიური რესპუბლიკა\'')
assert admin.selectedFeatureCount() == 1

adjara_only = QgsProcessingFeatureSourceDefinition(admin.id(), selectedFeaturesOnly=True)

processing.run('native:selectbylocation', {
    'INPUT': places,
    'PREDICATE': [6],            # within – შიგნითაა
    'INTERSECT': adjara_only,
    'METHOD': 0})
print('დასახლება აჭარაში:', places.selectedFeatureCount())    # 363

# მონიშნულებიდან მხოლოდ სოფლების დატოვება
places.selectByExpression('"fclass" = \'village\'', QgsVectorLayer.IntersectSelection)
print('მათ შორის სოფელი:', places.selectedFeatureCount())     # 316

places.removeSelection()
admin.removeSelection()
```

| `PREDICATE` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| კავშირი | intersects (კვეთს) | contains (შეიცავს) | disjoint (არ კვეთს) | equals (ემთხვევა) | touches (ეხება) | overlaps (გადაფარავს) | within (შიგნითაა) | crosses (გადაკვეთს) |

| `METHOD` (`selectbylocation`) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| რეჟიმი | ახალი | დამატება | **არსებულში** | **გამოკლება** |

!!! danger "`METHOD` კოდები ალგორითმებში განსხვავდება"
    `selectbylocation`-ში 2 ნიშნავს „არსებულში შერჩევას“, 3 – „გამოკლებას“. `selectbyattribute`-ში პირიქითაა. ეჭვის შემთხვევაში ნახეთ `processing.algorithmHelp('native:selectbylocation')`.

ახალი შრისთვის იგივე პარამეტრებით გამოიყენეთ `native:extractbylocation` (`METHOD`-ის ნაცვლად `OUTPUT`).

### 5.2 სივრცითი პირობა გამოსახულებაში

`overlay_*` ფუნქციები სხვა შრის გეომეტრიასთან კავშირს პირდაპირ გამოსახულებაში ამოწმებს, ამიტომ ატრიბუტულ პირობასთან ერთად ერთ სტრიქონში იწერება:

```sql
-- places
"fclass" = 'town' AND overlay_within('admin', filter:= "name" = 'აჭარის ავტონომიური რესპუბლიკა')

-- pois
"fclass" = 'cafe' AND overlay_intersects('buildings')

-- admin
"fclass" = 'admin_level6' AND overlay_contains('places', filter:= "fclass" = 'city')
```

```py title="overlay_expression.py" linenums="1"
places.selectByExpression(
    '"fclass" = \'town\' AND overlay_within(\'admin\', '
    'filter:= "name" = \'აჭარის ავტონომიური რესპუბლიკა\')')
print(places.selectedFeatureCount())                       # 5
places.removeSelection()
```

### 5.3 მანძილით შერჩევა (მეტრებში)

გრადუსებში მანძილს აზრი არ აქვს, ამიტომ ორივე შრე გადაგვყავს UTM-ში.

```py title="within_distance.py" linenums="1"
def to_utm(layer):
    return processing.run('native:reprojectlayer', {
        'INPUT': layer, 'TARGET_CRS': QgsCoordinateReferenceSystem('EPSG:32637'),
        'OUTPUT': 'memory:'})['OUTPUT']

pois_m = to_utm(pois)
roads_m = to_utm(roads)

primary = processing.run('native:extractbyexpression', {
    'INPUT': roads_m, 'EXPRESSION': '"fclass" = \'primary\'',
    'OUTPUT': 'memory:'})['OUTPUT']

cafes = processing.run('native:extractbyexpression', {
    'INPUT': pois_m, 'EXPRESSION': '"fclass" = \'cafe\'',
    'OUTPUT': 'memory:'})['OUTPUT']

near = processing.run('native:extractwithindistance', {
    'INPUT': cafes, 'REFERENCE': primary, 'DISTANCE': 50,
    'OUTPUT': 'memory:'})['OUTPUT']
print('კაფე primary გზიდან 50 მ-ში:', near.featureCount())   # 16
```

### 5.4 სივრცითი ინდექსი – საკუთარი ალგორითმი

`processing` ინდექსს თავად იყენებს. საკუთარ ციკლში კი ყველა წყვილის შემოწმება ნელია (7478 წერტილი × 3877 შენობა ≈ 29 მილიონი შემოწმება). ინდექსი ჯერ **მართკუთხა ჩარჩოებით** არჩევს კანდიდატებს, ზუსტი შემოწმება კი მხოლოდ მათზე ხდება.

```py title="spatial_index.py" linenums="1"
index = QgsSpatialIndex(pois.getFeatures())

big = QgsFeatureRequest().setFilterExpression(
    "area(transform($geometry, 'EPSG:4326', 'EPSG:32637')) > 2000")

inside_ids = set()
for building in buildings.getFeatures(big):
    geom = building.geometry()
    engine = QgsGeometry.createGeometryEngine(geom.constGet())
    engine.prepareGeometry()

    candidates = index.intersects(geom.boundingBox())          # სწრაფი წინასწარი შერჩევა
    for poi in pois.getFeatures(QgsFeatureRequest().setFilterFids(candidates)):
        if engine.intersects(poi.geometry().constGet()):       # ზუსტი შემოწმება
            inside_ids.add(poi.id())

pois.selectByIds(list(inside_ids))
print('POI დიდ შენობებში:', pois.selectedFeatureCount())     # 159
pois.removeSelection()
```

---

## 6. აგრეგაცია { #aggregation }

აგრეგაცია ბევრი ობიექტიდან **ერთ რიცხვს** (ან ჯგუფზე ერთ სტრიქონს) იღებს: რაოდენობა, ჯამი, საშუალო, მაქსიმუმი.

### 6.1 აგრეგატები გამოსახულებაში

```sql
-- places
count("osm_id", group_by:= "fclass")

sum("population", group_by:= "fclass", filter:= "population" > 0)

"population" = maximum("population", group_by:= "fclass")

-- admin
aggregate('places', 'count', "osm_id", filter:= intersects($geometry, geometry(@parent)))

array_length(overlay_contains('places', "osm_id", filter:= "fclass" = 'village'))

aggregate('places', 'concatenate', "name", concatenator:=', ', filter:= "fclass" = 'city' AND intersects($geometry, geometry(@parent)))
```

- `count`, `sum`, `mean`, `median`, `minimum`, `maximum` – მიმდინარე შრეზე;
- `aggregate('შრე', 'ფუნქცია', გამოსახულება, filter:=...)` – **სხვა** შრეზე;
- `geometry(@parent)` – მიმდინარე (გარე) ობიექტის გეომეტრია, `$geometry` კი ფილტრში `places`-ის გეომეტრიაა.

### 6.2 ახალი ველი: დასახლებების რაოდენობა რეგიონში

```py title="count_per_region.py" linenums="1"
regions = admin.materialize(
    QgsFeatureRequest().setFilterExpression('"fclass" = \'admin_level4\''))

counted = processing.run('native:countpointsinpolygon', {
    'POLYGONS': regions, 'POINTS': places,
    'FIELD': 'n_places', 'OUTPUT': 'memory:regions_counted'})['OUTPUT']

for f in sorted(counted.getFeatures(), key=lambda f: -f['n_places']):
    print(f['name'], int(f['n_places']))
project.addMapLayer(counted)
# აფხაზეთი 658, იმერეთი 574, სამეგრელო-ზემო სვანეთი 568, ... თბილისი 13
```

ინტერფეისში: **Vector → Analysis Tools → Count Points in Polygon**. ჯამის, საშუალოს და სხვა სტატისტიკისთვის გამოიყენეთ **Join attributes by location (summary)**:

```py title="join_summary.py" linenums="1"
summary = processing.run('native:joinbylocationsummary', {
    'INPUT': regions, 'JOIN': places,
    'PREDICATE': [1],                    # 1 = contains (ამ ალგორითმის სიით)
    'JOIN_FIELDS': ['population'],
    'SUMMARIES': [0, 5],                 # 0 = count, 5 = sum
    'DISCARD_NONMATCHING': False,
    'OUTPUT': 'memory:'})['OUTPUT']

print([f.name() for f in summary.fields()])
```

### 6.3 კატეგორიების მიხედვით

```py title="statistics_by_category.py" linenums="1"
stats = processing.run('qgis:statisticsbycategories', {
    'INPUT': roads,
    'VALUES_FIELD_NAME': 'maxspeed',
    'CATEGORIES_FIELD_NAME': ['fclass'],
    'OUTPUT': 'memory:road_stats'})['OUTPUT']

for f in stats.getFeatures():
    print(f['fclass'], f['count'], f['max'])
project.addMapLayer(stats)
```

`native:aggregate` უფრო მოქნილია: თავად ირჩევთ, რომელი გამოსავალი ველი რით დაითვალოს. აქ გზების სიგრძე კილომეტრებში ჯამდება კლასების მიხედვით:

```py title="aggregate_lengths.py" linenums="1"
road_km = processing.run('native:aggregate', {
    'INPUT': roads,
    'GROUP_BY': '"fclass"',
    'AGGREGATES': [
        {'aggregate': 'first_value', 'input': '"fclass"', 'name': 'fclass',
         'type': QVariant.String},
        {'aggregate': 'sum', 'name': 'km', 'type': QVariant.Double,
         'input': "length(transform($geometry, 'EPSG:4326', 'EPSG:32637')) / 1000"},
        {'aggregate': 'count', 'input': '"osm_id"', 'name': 'segments',
         'type': QVariant.Int}],
    'OUTPUT': 'memory:road_km'})['OUTPUT']

for f in sorted(road_km.getFeatures(), key=lambda f: -f['km'])[:6]:
    print(f['fclass'], round(f['km'], 1), f['segments'])
# service 364.4, residential 316.8, footway 170.8, tertiary 90.1, track 72.8, path 51.0 (კმ)
```

### 6.4 ვირტუალური შრე – SQL პირდაპირ პროექტის შრეებზე

**Layer → Add Layer → Add/Edit Virtual Layer**. SQL-ის `GROUP BY` ბევრი აგრეგაციისთვის ყველაზე მოკლე ჩანაწერია:

```py title="virtual_layer.py" linenums="1"
query = """
SELECT a.name AS region,
       count(*) AS settlements,
       sum(p.population) AS population
FROM admin a
JOIN places p ON ST_Contains(a.geometry, p.geometry)
WHERE a.fclass = 'admin_level4'
  AND p.fclass IN ('village', 'town', 'city', 'national_capital')
GROUP BY a.name
ORDER BY settlements DESC
"""
virtual = QgsVectorLayer(f'?query={query}', 'region_stats', 'virtual')
assert virtual.isValid(), virtual.dataProvider().error().message()

for f in virtual.getFeatures():
    print(f['region'], f['settlements'], f['population'])
# იმერეთი 518 510387, სამეგრელო-ზემო სვანეთი 419 303027, ...
```

!!! warning "ჯამი OSM-ის `population`-ზე"
    ეს **არ არის** რეგიონის მოსახლეობა: ბევრ დასახლებას ველი შევსებული არ აქვს (0), ზოგი რიცხვი კი მოძველებულია. ოფიციალური ციფრებისთვის გამოიყენეთ საქსტატის მონაცემი.

### 6.5 Python და `QgsAggregateCalculator`

```py title="aggregate_python.py" linenums="1"
from collections import defaultdict

# ერთი რიცხვი მთელ შრეზე
value, ok = places.aggregate(
    QgsAggregateCalculator.Sum, 'population',
    QgsAggregateCalculator.AggregateParameters(),
    QgsExpressionContext())
print(int(value))                                          # 5610784

# ჯგუფებად, საკუთარი ლოგიკით: POI-ების რაოდენობა და რამდენს აქვს სახელი
stats = defaultdict(lambda: [0, 0])
for f in pois.getFeatures():
    stats[f['fclass']][0] += 1
    stats[f['fclass']][1] += f['name'] != NULL

for fclass, (total, named) in sorted(stats.items(), key=lambda kv: -kv[1][0])[:5]:
    print(f'{fclass:12} {total:4}  სახელით: {named / total:.0%}')
```

### რომელი მეთოდი ავირჩიოთ

| საჭიროება | მეთოდი |
|-----------|--------|
| ერთი რიცხვის სწრაფად ნახვა | Statistics Panel, `layer.aggregate()` |
| რიცხვი თითოეული პოლიგონისთვის | `countpointsinpolygon`, `joinbylocationsummary` |
| ჯგუფებად ცხრილი | `statisticsbycategories`, `native:aggregate` |
| რთული შეერთება და რამდენიმე აგრეგატი | ვირტუალური შრე (SQL) |
| მნიშვნელობა, რომელიც მონაცემთან ერთად განახლდება | ვირტუალური ველი `aggregate()`-ით |

---

## 7. გამოსახულების შენახვა და ხელახლა გამოყენება { #saving }

| გზა | სად ინახება | ვის ხელმისაწვდომია |
|-----|-------------|---------------------|
| User expression | QGIS-ის პროფილი | მხოლოდ თქვენ, ყველა პროექტში |
| JSON ექსპორტი | ფაილი | ვისაც გაუზიარებთ |
| პროექტის ცვლადი, ვირტუალური ველი, ფილტრი, სტილი | `.qgz` პროექტი | ვინც პროექტს გახსნის |
| `.qml` სტილი | ფაილი | სხვა პროექტის იმავე შრეზე |
| საკუთარი ფუნქცია, სკრიპტი | `.py` ფაილი | კოდის სახით, git-ით |

### 7.1 შენახვა ინტერფეისში

1. **Select by Expression** ფანჯარაში დაწერეთ გამოსახულება.
2. დააჭირეთ **Add current expression to user expressions** (დისკეტის/პლუსის ხატულა ზემოთ), მიეცით სახელი და აღწერა.
3. გამოსახულება გამოჩნდება ფუნქციების ხეში, ჯგუფში **User expressions**.
4. იმავე პანელის **Export / Import user expressions** ღილაკებით JSON ფაილად გააზიარეთ.

ბოლოს გამოყენებული გამოსახულებები ავტომატურად ინახება ჯგუფში **Recent**.

### 7.2 შენახვა და ექსპორტი PyQGIS-ით

```py title="user_expressions.py" linenums="1"
from qgis.gui import QgsExpressionTreeView

tree = QgsExpressionTreeView()
tree.saveToUserExpressions(
    'პატარა ქალაქები',
    '"fclass" = \'town\' AND "population" BETWEEN 1 AND 10000',
    'town კლასის დასახლებები 10 000-მდე მოსახლეობით')

# წაკითხვა და გამოყენება
key = 'expressions/user/პატარა ქალაქები/expression'
saved = QgsSettings().value(key)
places.selectByExpression(saved)
print(places.selectedFeatureCount())                       # 64
places.removeSelection()

# ექსპორტი JSON-ად
path = gpkg.replace('topic03_osm.gpkg', 'my_expressions.json')
with open(path, 'w', encoding='utf-8') as fh:
    fh.write(bytes(tree.exportUserExpressions().toJson()).decode('utf-8'))
```

### 7.3 პროექტის ცვლადი – პარამეტრი, რომელსაც ერთ ადგილას ცვლით

```py title="project_variable.py" linenums="1"
QgsExpressionContextUtils.setProjectVariable(project, 'min_population', 10000)

places.selectByExpression('"population" >= @min_population')
print(places.selectedFeatureCount())                       # 37
places.removeSelection()
```

ინტერფეისში: **Project → Properties → Variables**.

### 7.4 ვირტუალური ველი

გამოსახულება ინახება პროექტში, ფაილი არ იცვლება, მნიშვნელობა კი ყოველთვის აქტუალურია.

```py title="virtual_field.py" linenums="1"
buildings.addExpressionField(
    "round(area(transform($geometry, @layer_crs, 'EPSG:32637')), 1)",
    QgsField('area_m2', QVariant.Double))

admin.addExpressionField(
    "array_length(overlay_contains('places', \"osm_id\"))",
    QgsField('n_places', QVariant.Int))

buildings.selectByExpression('"area_m2" > 1000')
print(buildings.selectedFeatureCount())                    # 170
buildings.removeSelection()
```

### 7.5 საკუთარი ფუნქცია

როცა გამოსახულება გრძელი ხდება, გადააქციეთ ფუნქციად. ინტერფეისში: **Expression → Function Editor**.

```py title="custom_function.py" linenums="1"
from qgis.core import qgsfunction
from qgis.utils import iface

@qgsfunction(args='auto', group='Custom', referenced_columns=[])
def name_script(text, feature, parent):
    """აბრუნებს სახელის დამწერლობას: georgian, cyrillic, latin, other."""
    if text is None or text == NULL:
        return NULL
    for label, first, last in (('georgian', 'ა', 'ჰ'),
                               ('cyrillic', 'Ѐ', 'ӿ'),
                               ('latin', 'A', 'z')):
        if any(first <= ch <= last for ch in text):
            return label
    return 'other'

places.selectByExpression('name_script("name") = \'cyrillic\'')
print(places.selectedFeatureCount())                       # 1027
places.removeSelection()
```

### 7.6 ფილტრი და სტილი

გამოსახულება სიმბოლიკაშიც „ცოცხლობს“: **Symbology → Rule-based**.

```py title="rule_based_style.py" linenums="1"
root = QgsRuleBasedRenderer.Rule(None)
for label, expr, color, width in (
        ('მთავარი',   '"fclass" IN (\'trunk\', \'primary\')',        '#d7191c', 0.9),
        ('მეორეული',  '"fclass" IN (\'secondary\', \'tertiary\')',   '#fdae61', 0.6),
        ('დანარჩენი', 'ELSE',                                        '#999999', 0.2)):
    symbol = QgsLineSymbol.createSimple({'color': color, 'width': str(width)})
    rule = QgsRuleBasedRenderer.Rule(symbol, filterExp=expr, label=label)
    root.appendChild(rule)

roads.setRenderer(QgsRuleBasedRenderer(root))
roads.triggerRepaint()

# სტილის შენახვა .qml ფაილად (სხვა პროექტში: roads.loadNamedStyle(path))
style_path = gpkg.replace('topic03_osm.gpkg', 'roads_by_class.qml')
print(roads.saveNamedStyle(style_path))

project.write(gpkg.replace('topic03_osm.gpkg', 'topic03.qgz'))
```

---

## 8. სავარჯიშოები { #exercises }

ჯერ დამოუკიდებლად სცადეთ. ამოხსნა დაკეცილ ბლოკშია. კოდი ვარაუდობს, რომ [`load_layers.py`](#data) უკვე გაშვებულია.

### დონე 1 – ატრიბუტული

**1.** რამდენი აფთიაქი და რამდენი ბანკომატია `pois` შრეში?

??? success "ამოხსნა"
    ```python
    for value in ('pharmacy', 'atm'):
        pois.selectByExpression(f'"fclass" = \'{value}\'')
        print(value, pois.selectedFeatureCount())
    pois.removeSelection()
    ```
    **შედეგი:** pharmacy – 215, atm – 223.

**2.** იპოვეთ გზები, რომლებსაც სიჩქარის ლიმიტი მითითებული აქვთ და ის 60 კმ/სთ-ს აღემატება.

??? success "ამოხსნა"
    ```python
    roads.selectByExpression('"maxspeed" > 60')
    print(roads.selectedFeatureCount())
    roads.removeSelection()
    ```
    **შედეგი:** 80 მონაკვეთი.

**3.** გამოიტანეთ 5 ყველაზე მრავალრიცხოვანი სოფელი.

??? success "ამოხსნა"
    ```python
    request = (QgsFeatureRequest()
               .setFilterExpression('"fclass" = \'village\'')
               .addOrderBy('"population"', ascending=False)
               .setLimit(5))
    for f in places.getFeatures(request):
        print(f['name'], f['population'])
    ```
    **შედეგი:** წეროვანი 7662, მარტყოფი 7397, სადახლო 7337, ყიზილ-აჯლო 7291, კარალეთი 6028.

### დონე 2 – სივრცითი

**4.** რომელ მუნიციპალიტეტში არ არის არც ერთი `town` ან `city`?

??? success "ამოხსნა"
    ```python
    admin.selectByExpression(
        '"fclass" = \'admin_level6\' AND NOT overlay_intersects(\'places\', '
        'filter:= "fclass" IN (\'town\', \'city\', \'national_capital\'))')
    print(admin.selectedFeatureCount())
    for f in admin.selectedFeatures():
        print(f['name'])
    admin.removeSelection()
    ```
    **შედეგი:** 4 – ხელვაჩაურის მუნიციპალიტეტი და სამი ერთეული ოკუპირებულ ტერიტორიებზე, რომლებიც OSM-ში ადგილობრივი ენებითაა დასახელებული.

**5.** რამდენი სასტუმრო (`hotel`) მდებარეობს ცენტრის შენობების შიგნით?

??? success "ამოხსნა"
    ```python
    pois.selectByExpression('"fclass" = \'hotel\' AND overlay_intersects(\'buildings\')')
    print(pois.selectedFeatureCount())
    pois.removeSelection()
    ```
    **შედეგი:** 114. `buildings` მხოლოდ ქალაქის ცენტრს ფარავს.

### დონე 3 – აგრეგაცია და შენახვა

**6.** რომელ რეგიონშია ყველაზე მეტი სოფელი?

??? success "ამოხსნა"
    ```python
    ctx = QgsExpressionContext(QgsExpressionContextUtils.globalProjectLayerScopes(admin))
    expr = QgsExpression(
        "array_length(overlay_contains('places', \"osm_id\", filter:= \"fclass\" = 'village'))")
    totals = {}
    request = QgsFeatureRequest().setFilterExpression('"fclass" = \'admin_level4\'')
    for f in admin.getFeatures(request):
        ctx.setFeature(f)
        totals[f['name']] = expr.evaluate(ctx)
    best = max(totals, key=totals.get)
    print(best, totals[best])
    ```
    **შედეგი:** იმერეთი, 506.

**7.** შეინახეთ user expression-ად „ხიდები და გვირაბები“, შემდეგ წაიკითხეთ და გამოიყენეთ კოდით.

??? success "ამოხსნა"
    ```python
    from qgis.gui import QgsExpressionTreeView
    QgsExpressionTreeView().saveToUserExpressions(
        'ხიდები და გვირაბები', '"bridge" = \'T\' OR "tunnel" = \'T\'', 'გზის ნაგებობები')
    roads.selectByExpression(
        QgsSettings().value('expressions/user/ხიდები და გვირაბები/expression'))
    print(roads.selectedFeatureCount())
    roads.removeSelection()
    ```
    **შედეგი:** 380 მონაკვეთი.

### დონე 4 – შეცდომის პოვნა

თითოეულ სტრიქონში ერთი შეცდომაა. იპოვეთ, ახსენით და გაასწორეთ (გამოიყენეთ [`check()` ფუნქცია](#syntax)).

```python
bad = [
    (places, "'fclass' = 'town'"),
    (places, '"name" = NULL'),
    (roads,  '"maxspeed" > 40 AND "fclass" = \'primary\' OR \'secondary\''),
    (pois,   '"fclass" = "cafe"'),
    (places, '"Population" > 1000 AND "fclass" IN \'town\', \'city\''),
]
```

??? success "ახსნა"
    1. `'fclass'` ერთმაგ ბრჭყალშია, ე.ი. ტექსტია და არა ველი: ტექსტი `fclass` არასდროს უდრის `town`-ს (0 ობიექტი, შეცდომის გარეშე). სწორია `"fclass" = 'town'`.
    2. `= NULL` ყოველთვის „უცნობია“. სწორია `"name" IS NULL`.
    3. `OR 'secondary'` არ არის პირობა. სწორია `"maxspeed" > 40 AND "fclass" IN ('primary', 'secondary')`.
    4. `"cafe"` ველად აღიქმება. სწორია `'cafe'`.
    5. `IN`-ს ფრჩხილები სჭირდება: `IN ('town', 'city')`. (ველის სახელში დიდი `P` შეცდომა არ არის: QGIS ველის სახელებში რეგისტრს არ არჩევს.)

---

## 9. თვითშემოწმების ტესტი { #tests }

ინტერაქტიული ვერსია: [ქვიზი „PyQGIS პროგრამირება“](../../../Quiz/index.md#pyqgis) → **6. მონაცემთა შერჩევა და აგრეგაცია**.

### დახურული კითხვები

**1.** რომელია სწორი გამოსახულება?<br>
ა) `'fclass' = "town"` ბ) `"fclass" = 'town'` გ) `fclass == town`

??? question "პასუხი"
    **ბ.** ორმაგი ბრჭყალი ველისთვისაა, ერთმაგი – ტექსტისთვის.

**2.** რას აკეთებს `selectByExpression`, თუ გამოსახულება სინტაქსურად არასწორია?<br>
ა) აგდებს Python-ის გამონაკლისს ბ) არაფერს მონიშნავს გ) ყველაფერს მონიშნავს

??? question "პასუხი"
    **ბ.** ამიტომ შეამოწმეთ `QgsExpression.hasParserError()`-ით.

**3.** რომელი მეთოდი ცვლის შრის ხილულ ობიექტებს ფაილის შეუცვლელად?<br>
ა) `setSubsetString` ბ) `deleteSelectedFeatures` გ) `materialize`

??? question "პასუხი"
    **ა.**

**4.** რა ენაზე იწერება `setSubsetString`-ის პირობა?<br>
ა) Python ბ) QGIS გამოსახულება გ) მონაცემთა წყაროს SQL

??? question "პასუხი"
    **გ.**

**5.** `selectbylocation`-ში `PREDICATE: [6]` ნიშნავს:<br>
ა) within ბ) disjoint გ) crosses

??? question "პასუხი"
    **ა.**

**6.** `"population" > 0` პირობა რატომ გვჭირდება საშუალოს დათვლისას?<br>
ა) 0 OSM-ში „უცნობს“ ნიშნავს ბ) უარყოფითი რიცხვების გამო გ) სისწრაფისთვის

??? question "პასუხი"
    **ა.**

**7.** `count("osm_id", group_by:="fclass")` თითოეული ობიექტისთვის აბრუნებს:<br>
ა) შრის ყველა ობიექტის რაოდენობას ბ) მისივე `fclass` ჯგუფის რაოდენობას გ) 1-ს

??? question "პასუხი"
    **ბ.**

**8.** რომელი ფუნქცია ითვლის აგრეგატს **სხვა** შრეზე?<br>
ა) `sum()` ბ) `aggregate()` გ) `coalesce()`

??? question "პასუხი"
    **ბ.**

**9.** რატომ არ ვზომავთ მანძილს პირდაპირ EPSG:4326-ში?<br>
ა) ერთეული გრადუსია ბ) QGIS ვერ ზომავს გ) ფაილი იშლება

??? question "პასუხი"
    **ა.**

**10.** სივრცითი ინდექსი აბრუნებს:<br>
ა) ზუსტად გადამკვეთ ობიექტებს ბ) კანდიდატებს მართკუთხა ჩარჩოს მიხედვით გ) მანძილებს

??? question "პასუხი"
    **ბ.** ამიტომ საჭიროა დამატებითი ზუსტი შემოწმება.

**11.** სად ინახება user expression?<br>
ა) shapefile-ში ბ) QGIS-ის პროფილში გ) GeoPackage-ში

??? question "პასუხი"
    **ბ.** სხვისთვის გასაზიარებლად გააკეთეთ JSON ექსპორტი.

**12.** რა განსხვავებაა ვირტუალურ და ჩვეულებრივ ველს შორის?<br>
ა) ვირტუალური ფაილში არ იწერება და ყოველ ჯერზე გამოითვლება ბ) ვირტუალური მხოლოდ ტექსტია გ) განსხვავება არ არის

??? question "პასუხი"
    **ა.**

### ღია კითხვები

1. შეადარეთ `selectByExpression`, `getFeatures(QgsFeatureRequest)` და `setSubsetString`. როდის რომელს აირჩევთ და რატომ?
2. რატომ შეიძლება იყოს მცდარი დასკვნა OSM-ის `population` ველის ჯამიდან? რას გააკეთებდით შედეგის გადასამოწმებლად?
3. ახსენით, როგორ აჩქარებს სივრცითი ინდექსი შერჩევას.

### პრაქტიკული (თითო 5–10 წუთი)

1. მონიშნეთ აჭარის `town` დასახლებები, შეინახეთ ცალკე GeoPackage-ში.
2. დათვალეთ POI-ები `fclass`-ის მიხედვით და გამოიტანეთ პირველი ათეული.
3. დაწერეთ საკუთარი ფუნქცია `road_group(fclass)`, რომელიც აბრუნებს `'მთავარი'`, `'ადგილობრივი'` ან `'საფეხმავლო'`, და გამოიყენეთ rule-based სტილში.

---

## 10. AI-ს გამოყენება გამოსახულების გამართვისას { #ai }

AI ასისტენტი კარგად ხსნის შეცდომის შეტყობინებას და სინტაქსს (ბრჭყალები, ველის სახელები, ოპერატორები, ტიპები). შეფასებით დავალებაში გამოიყენეთ **მხოლოდ მაშინ, როცა დავალების პირობა ამას პირდაპირ უშვებს**.

კარგი მოთხოვნა შეიცავს კონტექსტს:

```text
QGIS 3.44. შრე roads, ველები: fclass (String), maxspeed (Integer, 0 = უცნობი).
გამოსახულება: "maxspeed" > 40 AND "fclass" = 'primary' OR 'secondary'
ველი მხოლოდ primary/secondary გზებს 40-ზე მეტი ლიმიტით, ვიღებ სხვა შედეგს.
ამიხსენი რა არის არასწორი.
```

შემდეგ **აუცილებლად გადაამოწმეთ**:

- [ ] გამოსახულება `check()`-ს გადის;
- [ ] შედეგის რაოდენობა აზრიანია (შეადარეთ Statistics Panel-ს);
- [ ] რამდენიმე მონიშნული ობიექტი ხელით ნახეთ ატრიბუტულ ცხრილში;
- [ ] შეგიძლიათ თითოეული ნაწილის ახსნა.

ნამუშევარში მიუთითეთ გამოყენებული ინსტრუმენტი, ძირითადი მოთხოვნა და როგორ გადაამოწმეთ შედეგი.

---

## დამატებითი რესურსები

- [QGIS დოკუმენტაცია: Expressions](https://docs.qgis.org/latest/en/docs/user_manual/expressions/expression.html)
- [PyQGIS Cookbook: Using Vector Layers](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/vector.html)
- [სივრცითი მონიშვნის ვარიაციები](PyQGIS_Spatial_Selection.md)
- [გაანგარიშებები ცხრილში](PyQGIS_Calc_Attrib_Expressions.md)
