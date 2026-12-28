# Selecting, filtering and aggregating data

This topic answers three questions: **how do we find the features we need**, **how do we count and summarise them**, and **how do we save an expression** so that we do not have to write it again. All examples use OpenStreetMap (OSM) data for Georgia.

??? abstract "Contents"
    1. [Data and setup](#data)
    2. [Expression syntax](#syntax)
    3. [Selection in the QGIS interface](#gui)
    4. [Attribute selection with PyQGIS](#attribute)
    5. [Spatial selection](#spatial)
    6. [Aggregation](#aggregation)
    7. [Saving and reusing expressions](#saving)
    8. [Exercises](#exercises)
    9. [Self-check test](#tests)
    10. [Using AI](#ai)

```mermaid
flowchart TD
    Q{What do you need?} -->|Select features on the map| S[selectByExpression / selectbylocation]
    Q -->|Loop over features in code| R[getFeatures + QgsFeatureRequest]
    Q -->|Temporarily show only part of a layer| F[setSubsetString]
    Q -->|A new layer or file| P[extractbyexpression / extractbylocation]
    Q -->|Count, sum, mean| A[aggregate, statistics, virtual layer]
```

---

## 1. Data and setup { #data }

Download [`topic03_osm.zip`](../sample_data/topic_03/topic03_osm.zip) (3 MB) and unzip it, for example into `C:/Users/Public/Documents/topic03/`. It holds one GeoPackage with five layers (EPSG:4326):

| Layer | Geometry | Features | Main fields | Coverage |
|-------|----------|----------|-------------|----------|
| `places` | point | 5104 | `fclass`, `population`, `name` | Georgia |
| `admin` | polygon | 89 | `fclass` (`admin_level4` – region, `admin_level6` – municipality), `name` | Georgia |
| `pois` | point | 7478 | `fclass` (cafe, pharmacy, hotel...), `name` | Batumi |
| `roads` | line | 11739 | `fclass`, `name`, `maxspeed`, `oneway`, `bridge`, `tunnel` | Batumi |
| `buildings` | polygon | 3877 | `type`, `name` | Batumi city centre |

Data © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), [Geofabrik](https://download.geofabrik.de/europe/georgia.html) extract of 2026-10-13. A newer extract will give different counts. Names in the data are mostly in Georgian, so some examples compare with Georgian text such as `'აჭარის ავტონომიური რესპუბლიკა'` (Autonomous Republic of Adjara): copy it as it is.

!!! warning "OSM data is raw"
    OSM is made by volunteers: some features have no name (`NULL`), and `maxspeed = 0` or `population = 0` mean **"unknown"**, not zero. Keep this in mind when you select features or compute averages.

### Loading the layers

Run this code **first** (**Plugins → Python Console**, ++ctrl+alt+p++). The other examples use the variables it creates.

```py title="load_layers.py" linenums="1"
from qgis.core import *
from qgis.PyQt.QtCore import QVariant
import processing

gpkg = r'C:/Users/Public/Documents/topic03/topic03_osm.gpkg'
project = QgsProject.instance()

def load(name):
    """Returns the project layer; loads it from the GeoPackage if it is missing."""
    found = project.mapLayersByName(name)
    if found:
        return found[0]
    layer = QgsVectorLayer(f'{gpkg}|layername={name}', name, 'ogr')
    if not layer.isValid():
        raise ValueError(f'Layer not loaded: {name}')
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

### Get to know the data before selecting

Before you write a condition, look at **which values the field really holds**. The most common reason for an "empty result" is a value that was assumed wrongly.

```py title="explore.py" linenums="1"
from collections import Counter

idx = places.fields().lookupField('fclass')
print(sorted(places.uniqueValues(idx)))

# number of features in each class
counts = Counter(f['fclass'] for f in places.getFeatures())
for value, n in counts.most_common():
    print(value, n)
```

Result: `village` 3676, `locality` 669, `hamlet` 556, `suburb` 96, `town` 80, `farm` 10, `city` 8, `region` 7, `national_capital` 2. Tbilisi is a `national_capital`, so `"fclass" = 'city'` does **not** include it.

---

## 2. Expression syntax { #syntax }

A QGIS expression is the same everywhere: in *Select by Expression*, the *Field Calculator*, filters, symbology, labels and PyQGIS.

### Quotes

| Notation | Meaning | Example |
|----------|---------|---------|
| `"..."` double | **field name** | `"fclass"` |
| `'...'` single | **text value** | `'village'` |
| no quotes | number, function, boolean | `1000`, `lower()`, `TRUE` |

`"fclass" = "village"` is a mistake: QGIS reads `village` as a **field name**.

### Operators and functions

Try the examples in the *Select by Expression* window (the comment names the layer).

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

coalesce("name", "ref", 'no name') <> 'no name'
```

| Operator | Purpose |
|----------|---------|
| `=`, `<>`, `>`, `>=`, `<`, `<=` | comparison |
| `AND`, `OR`, `NOT` | logic. `AND` is evaluated before `OR`, so use brackets |
| `IN (...)` | one of several values |
| `LIKE` / `ILIKE` | pattern: `%` – any number of characters, `_` – one character. `ILIKE` ignores letter case |
| `IS NULL` / `IS NOT NULL` | empty value. `"name" = NULL` **never** works |
| `\|\|` | joins text: `"fclass" \|\| ': ' \|\| "name"` |

### Using geometry

The layers are in degrees (EPSG:4326), so before measuring in metres or square metres we transform the geometry into a projected system (UTM 37N, `EPSG:32637`, for Batumi):

```sql
-- buildings
area(transform($geometry, @layer_crs, 'EPSG:32637')) > 1000

-- roads
length(transform($geometry, @layer_crs, 'EPSG:32637')) > 500

-- places
x($geometry) < 42 AND "fclass" IN ('city', 'town')
```

!!! note "`$area` and `$length`"
    `$area` and `$length` depend on the project's ellipsoid and measurement units (**Project → Properties → General**). `area(transform(...))` gives the same result everywhere.

### Matching types

`maxspeed` and `population` are numeric fields, while `bridge` and `oneway` are text (`'T'`, `'F'`, `'B'`). To compare a number stored as text, use `to_int()` or `to_real()`:

```sql
-- roads
to_string("maxspeed") || ' km/h' = '60 km/h'

-- places
to_int("osm_id") % 2 = 0
```

### Reading errors

A QGIS expression can fail in **two ways**: at parsing and at evaluation. In PyQGIS `selectByExpression` **does not raise an exception** on an error, it just selects nothing. So check the expression first:

```py title="check_expression.py" linenums="1"
def check(layer, text):
    """True if the expression is valid and can be evaluated on this layer."""
    expr = QgsExpression(text)
    if expr.hasParserError():
        print('Syntax:', expr.parserErrorString())
        return False

    context = QgsExpressionContext(
        QgsExpressionContextUtils.globalProjectLayerScopes(layer))

    missing = [c for c in expr.referencedColumns()
               if c != QgsFeatureRequest.ALL_ATTRIBUTES
               and layer.fields().lookupField(c) < 0]
    if missing:
        print('No such field:', missing)
        return False

    feature = next(layer.getFeatures(), QgsFeature())
    context.setFeature(feature)
    expr.evaluate(context)
    if expr.hasEvalError():
        print('Evaluation:', expr.evalErrorString())
        return False
    return True

check(places, '"fclass" = \'town\'')      # True
check(places, '"fclass" = "town"')        # there is no field town
check(places, '"fclass" = \'town')        # syntax: unclosed quote
```

| Symptom | Likely cause |
|---------|--------------|
| 0 features, no error shown | value in double quotes; letter case (`'Town'`); an extra space |
| `syntax error, unexpected ...` | a missing operator, bracket or quote |
| `Column 'x' not found` | wrong field name, or another layer is chosen |
| `Cannot convert 'abc' to int` | text is compared with a number |
| Python `SyntaxError` | a quote inside the Python string is not escaped (see below) |

!!! tip "Quotes inside a Python string"
    All three lines build the same expression. The third is the easiest to read:
    ```python
    expr = '"fclass" = \'town\''
    expr = "\"fclass\" = 'town'"
    expr = """ "fclass" = 'town' """
    ```
    If the value comes from a variable, use `QgsExpression.quotedColumnRef()` and `QgsExpression.quotedValue()`. They add the quotes themselves, and a name with an apostrophe will not break the expression:
    ```python
    name = 'ქობულეთი'
    expr = f'{QgsExpression.quotedColumnRef("name")} = {QgsExpression.quotedValue(name)}'
    ```

---

## 3. Selection in the QGIS interface { #gui }

Before writing code, try the same task in the interface: you can check the expression at once.

| Tool | Where | When to use it |
|------|-------|----------------|
| **Select by Expression** | attribute table or **Edit → Select** | a complex condition; function help and field values (**All Unique**) are on the right |
| **Select by Value** | **Edit → Select → Select Features by Value** (++f3++) | a simple search through a form, without code |
| **Select by Location** | **Vector → Research Tools** | selection by spatial relation to another layer |
| **Filter** (Query Builder) | right-click the layer → **Filter** | keep only part of the layer (SQL) |
| **Statistics Panel** | **View → Panels → Statistics** (++ctrl+6++) | field statistics; turn on **Selected features only** |

The arrow next to the **Select by Expression** button sets the mode: new selection, add to selection, remove from selection, filter within selection.

**Task in the interface:** select all pharmacies in `pois` (`"fclass" = 'pharmacy'`), then check in the Statistics Panel how many of them have a name. Result: 215 pharmacies.

---

## 4. Attribute selection with PyQGIS { #attribute }

One task, five ways. The difference is **what you get as a result**.

### 4.1 `selectByExpression` – selection on the map

```py title="select_by_expression.py" linenums="1"
places.selectByExpression('"fclass" = \'town\'')
print(places.selectedFeatureCount())                      # 80

# add to the current selection
places.selectByExpression('"fclass" = \'city\'', QgsVectorLayer.AddToSelection)
print(places.selectedFeatureCount())                      # 88

# remove from the current selection
places.selectByExpression('"population" < 10000', QgsVectorLayer.RemoveFromSelection)
print(places.selectedFeatureCount())                      # 24

# filter within the selection
places.selectByExpression('"fclass" = \'town\'', QgsVectorLayer.IntersectSelection)
print(places.selectedFeatureCount())                      # 16

for f in places.selectedFeatures():
    print(f['name'], f['population'])

places.removeSelection()
```

Other useful methods: `selectAll()`, `invertSelection()`, `selectByIds([...])`, `selectedFeatureIds()`, `iface.mapCanvas().zoomToSelected(places)`.

### 4.2 `getFeatures` + `QgsFeatureRequest` – loop over features without selecting

The fastest and cleanest way when only the code needs the data.

```py title="feature_request.py" linenums="1"
request = (QgsFeatureRequest()
           .setFilterExpression('"fclass" = \'town\' AND "population" > 0')
           .setSubsetOfAttributes(['name', 'population'], places.fields())
           .setFlags(QgsFeatureRequest.NoGeometry)       # geometry is not needed
           .addOrderBy('"population"', ascending=False)
           .setLimit(5))

for f in places.getFeatures(request):
    print(f['name'], f['population'])
```

### 4.3 `setSubsetString` – a temporary layer filter

The layer behaves as if the other features did not exist. The file is not changed.

```py title="subset_string.py" linenums="1"
roads.setSubsetString("\"fclass\" IN ('primary', 'secondary', 'tertiary')")
print(sum(1 for _ in roads.getFeatures()))                 # 879

roads.setSubsetString('')                                  # remove the filter
print(roads.featureCount())                                # 11739
```

!!! note "Why not `featureCount()`"
    When several layers of one GeoPackage are open, `featureCount()` may return `-1` or `-2` ("count unknown") after filtering. In that case count the features with `getFeatures()`.

!!! warning "QGIS expressions do **not** work here"
    `setSubsetString` takes the **SQL of the data source** (SQLite in GeoPackage, PostgreSQL in PostGIS). SQLite has no `ILIKE`, and `$area` and `regexp_match` are not SQL functions. Note: on GeoPackage the method returns `True` even for such a condition, and the layer simply becomes **empty** (the error only shows in the log):
    ```python
    places.setSubsetString("\"name\" ILIKE 'ბათ%'")
    print(len(list(places.getFeatures())))      # 0 – the condition did not run
    places.setSubsetString("lower(\"name\") LIKE 'ბათ%'")
    print(len(list(places.getFeatures())))      # 2
    places.setSubsetString('')
    ```

### 4.4 Processing – a new layer or a selection through an algorithm

```py title="processing_extract.py" linenums="1"
result = processing.run('native:extractbyexpression', {
    'INPUT': roads,
    'EXPRESSION': '"bridge" = \'T\'',
    'OUTPUT': 'memory:bridges',          # to show it in the project
    'FAIL_OUTPUT': 'memory:other'})      # the remaining features

bridges = result['OUTPUT']
print(bridges.featureCount(), result['FAIL_OUTPUT'].featureCount())   # 186 11553
project.addMapLayer(bridges)
```

For a simple condition there is `qgis:selectbyattribute`, where the operator is given as a number:

```py title="select_by_attribute.py" linenums="1"
processing.run('qgis:selectbyattribute', {
    'INPUT': pois, 'FIELD': 'fclass',
    'OPERATOR': 0,          # =
    'VALUE': 'cafe',
    'METHOD': 0})           # new selection
print(pois.selectedFeatureCount())                         # 338
pois.removeSelection()
```

| `OPERATOR` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Meaning | `=` | `≠` | `>` | `≥` | `<` | `≤` | begins with | contains | is null | is not null | does not contain |

| `METHOD` (`selectbyattribute`) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Mode | new | add | **remove** | **within** |

### 4.5 Plain Python

Handy when the condition is hard to write as an expression.

```py title="python_filter.py" linenums="1"
def has_georgian(text):
    return any('ა' <= ch <= 'ჰ' for ch in text)

not_georgian = [f for f in places.getFeatures()
                if f['name'] != NULL and not has_georgian(f['name'])]
print(len(not_georgian))                                   # 1059

places.selectByIds([f.id() for f in not_georgian])
places.removeSelection()
```

A `NULL` field is a special value in PyQGIS: compare with `NULL`, otherwise a text function will raise an error.

### Comparison

| Method | Result | Syntax | When |
|--------|--------|--------|------|
| `selectByExpression` | features highlighted in yellow | QGIS expression | visual check, input for the next tool |
| `getFeatures(request)` | iterator | QGIS expression | reporting in code |
| `setSubsetString` | layer filter | source SQL | large data, a filter saved in the project |
| `extractbyexpression` | new layer | QGIS expression | you need the result separately |
| Python | list | Python | complex logic |

### Saving the result to a file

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

# without selecting: a new temporary layer from a request
cities = places.materialize(
    QgsFeatureRequest().setFilterExpression('"fclass" = \'city\''))
print(cities.featureCount())                               # 8
```

---

## 5. Spatial selection { #spatial }

Spatial selection picks features by **location**: "which settlements are in Adjara", "which cafés are within 50 metres of a road".

### 5.1 `native:selectbylocation`

```py title="select_by_location.py" linenums="1"
# the "mask": the polygon of Adjara
admin.selectByExpression(
    '"fclass" = \'admin_level4\' AND "name" = \'აჭარის ავტონომიური რესპუბლიკა\'')
assert admin.selectedFeatureCount() == 1

adjara_only = QgsProcessingFeatureSourceDefinition(admin.id(), selectedFeaturesOnly=True)

processing.run('native:selectbylocation', {
    'INPUT': places,
    'PREDICATE': [6],            # within
    'INTERSECT': adjara_only,
    'METHOD': 0})
print('Settlements in Adjara:', places.selectedFeatureCount())    # 363

# keep only the villages among the selected
places.selectByExpression('"fclass" = \'village\'', QgsVectorLayer.IntersectSelection)
print('Of them villages:', places.selectedFeatureCount())         # 316

places.removeSelection()
admin.removeSelection()
```

| `PREDICATE` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Relation | intersects | contains | disjoint | equals | touches | overlaps | within | crosses |

| `METHOD` (`selectbylocation`) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Mode | new | add | **within** | **remove** |

!!! danger "`METHOD` codes differ between algorithms"
    In `selectbylocation`, 2 means "select within the current selection" and 3 means "remove from it". In `selectbyattribute` it is the other way round. When in doubt, run `processing.algorithmHelp('native:selectbylocation')`.

For a new layer use `native:extractbylocation` with the same parameters (`OUTPUT` instead of `METHOD`).

### 5.2 A spatial condition inside an expression

The `overlay_*` functions test the relation to another layer's geometry inside the expression, so it goes into one line together with the attribute condition:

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

### 5.3 Selection by distance (in metres)

A distance in degrees is meaningless, so we transform both layers into UTM.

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
print('Cafés within 50 m of a primary road:', near.featureCount())   # 16
```

### 5.4 Spatial index – your own algorithm

`processing` uses an index by itself. In your own loop, testing every pair is slow (7478 points × 3877 buildings ≈ 29 million tests). The index first picks candidates by **bounding boxes**, and the exact test runs only on them.

```py title="spatial_index.py" linenums="1"
index = QgsSpatialIndex(pois.getFeatures())

big = QgsFeatureRequest().setFilterExpression(
    "area(transform($geometry, 'EPSG:4326', 'EPSG:32637')) > 2000")

inside_ids = set()
for building in buildings.getFeatures(big):
    geom = building.geometry()
    engine = QgsGeometry.createGeometryEngine(geom.constGet())
    engine.prepareGeometry()

    candidates = index.intersects(geom.boundingBox())          # fast pre-selection
    for poi in pois.getFeatures(QgsFeatureRequest().setFilterFids(candidates)):
        if engine.intersects(poi.geometry().constGet()):       # exact test
            inside_ids.add(poi.id())

pois.selectByIds(list(inside_ids))
print('POIs in big buildings:', pois.selectedFeatureCount())     # 159
pois.removeSelection()
```

---

## 6. Aggregation { #aggregation }

Aggregation turns many features into **one number** (or one row per group): count, sum, mean, maximum.

### 6.1 Aggregates in expressions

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

- `count`, `sum`, `mean`, `median`, `minimum`, `maximum` – over the current layer;
- `aggregate('layer', 'function', expression, filter:=...)` – over **another** layer;
- `geometry(@parent)` is the geometry of the current (outer) feature, while `$geometry` inside the filter is the geometry from `places`.

### 6.2 A new field: number of settlements in a region

```py title="count_per_region.py" linenums="1"
regions = admin.materialize(
    QgsFeatureRequest().setFilterExpression('"fclass" = \'admin_level4\''))

counted = processing.run('native:countpointsinpolygon', {
    'POLYGONS': regions, 'POINTS': places,
    'FIELD': 'n_places', 'OUTPUT': 'memory:regions_counted'})['OUTPUT']

for f in sorted(counted.getFeatures(), key=lambda f: -f['n_places']):
    print(f['name'], int(f['n_places']))
project.addMapLayer(counted)
# Abkhazia 658, Imereti 574, Samegrelo-Zemo Svaneti 568, ... Tbilisi 13
```

In the interface: **Vector → Analysis Tools → Count Points in Polygon**. For sums, means and other statistics use **Join attributes by location (summary)**:

```py title="join_summary.py" linenums="1"
summary = processing.run('native:joinbylocationsummary', {
    'INPUT': regions, 'JOIN': places,
    'PREDICATE': [1],                    # 1 = contains (in this algorithm's list)
    'JOIN_FIELDS': ['population'],
    'SUMMARIES': [0, 5],                 # 0 = count, 5 = sum
    'DISCARD_NONMATCHING': False,
    'OUTPUT': 'memory:'})['OUTPUT']

print([f.name() for f in summary.fields()])
```

### 6.3 By category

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

`native:aggregate` is more flexible: you decide what each output field computes. Here road lengths in kilometres are summed by class:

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
# service 364.4, residential 316.8, footway 170.8, tertiary 90.1, track 72.8, path 51.0 (km)
```

### 6.4 Virtual layer – SQL directly on the project layers

**Layer → Add Layer → Add/Edit Virtual Layer**. For many aggregations SQL `GROUP BY` is the shortest way to write them:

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
# Imereti 518 510387, Samegrelo-Zemo Svaneti 419 303027, ...
```

!!! warning "Summing OSM `population`"
    This is **not** the population of a region: many settlements have the field empty (0), and some numbers are outdated. For official figures use Geostat (the National Statistics Office of Georgia).

### 6.5 Python and `QgsAggregateCalculator`

```py title="aggregate_python.py" linenums="1"
from collections import defaultdict

# one number over the whole layer
value, ok = places.aggregate(
    QgsAggregateCalculator.Sum, 'population',
    QgsAggregateCalculator.AggregateParameters(),
    QgsExpressionContext())
print(int(value))                                          # 5610784

# grouped, with your own logic: number of POIs and how many have a name
stats = defaultdict(lambda: [0, 0])
for f in pois.getFeatures():
    stats[f['fclass']][0] += 1
    stats[f['fclass']][1] += f['name'] != NULL

for fclass, (total, named) in sorted(stats.items(), key=lambda kv: -kv[1][0])[:5]:
    print(f'{fclass:12} {total:4}  named: {named / total:.0%}')
```

### Which method to choose

| Need | Method |
|------|--------|
| a quick look at one number | Statistics Panel, `layer.aggregate()` |
| a number for each polygon | `countpointsinpolygon`, `joinbylocationsummary` |
| a table by groups | `statisticsbycategories`, `native:aggregate` |
| a complex join with several aggregates | virtual layer (SQL) |
| a value that updates with the data | virtual field with `aggregate()` |

---

## 7. Saving and reusing expressions { #saving }

| Way | Where it is stored | Who can use it |
|-----|--------------------|----------------|
| User expression | QGIS profile | only you, in every project |
| JSON export | file | whoever you share it with |
| Project variable, virtual field, filter, style | `.qgz` project | whoever opens the project |
| `.qml` style | file | the same layer in another project |
| Custom function, script | `.py` file | as code, through git |

### 7.1 Saving in the interface

1. Write the expression in the **Select by Expression** window.
2. Press **Add current expression to user expressions** (the save/plus icon at the top), give it a name and a description.
3. It appears in the function tree, in the **User expressions** group.
4. Share it as a JSON file with the **Export / Import user expressions** buttons of the same panel.

Recently used expressions are kept automatically in the **Recent** group.

### 7.2 Saving and exporting with PyQGIS

```py title="user_expressions.py" linenums="1"
from qgis.gui import QgsExpressionTreeView

tree = QgsExpressionTreeView()
tree.saveToUserExpressions(
    'Small towns',
    '"fclass" = \'town\' AND "population" BETWEEN 1 AND 10000',
    'Settlements of class town with up to 10,000 residents')

# read it back and use it
key = 'expressions/user/Small towns/expression'
saved = QgsSettings().value(key)
places.selectByExpression(saved)
print(places.selectedFeatureCount())                       # 64
places.removeSelection()

# export as JSON
path = gpkg.replace('topic03_osm.gpkg', 'my_expressions.json')
with open(path, 'w', encoding='utf-8') as fh:
    fh.write(bytes(tree.exportUserExpressions().toJson()).decode('utf-8'))
```

### 7.3 Project variable – a parameter you change in one place

```py title="project_variable.py" linenums="1"
QgsExpressionContextUtils.setProjectVariable(project, 'min_population', 10000)

places.selectByExpression('"population" >= @min_population')
print(places.selectedFeatureCount())                       # 37
places.removeSelection()
```

In the interface: **Project → Properties → Variables**.

### 7.4 Virtual field

The expression is stored in the project, the file does not change, and the value is always up to date.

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

### 7.5 Custom function

When an expression gets long, turn it into a function. In the interface: **Expression → Function Editor**.

```py title="custom_function.py" linenums="1"
from qgis.core import qgsfunction
from qgis.utils import iface

@qgsfunction(args='auto', group='Custom', referenced_columns=[])
def name_script(text, feature, parent):
    """Returns the script of a name: georgian, cyrillic, latin, other."""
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

### 7.6 Filter and style

An expression also works in symbology: **Symbology → Rule-based**.

```py title="rule_based_style.py" linenums="1"
root = QgsRuleBasedRenderer.Rule(None)
for label, expr, color, width in (
        ('Main',      '"fclass" IN (\'trunk\', \'primary\')',        '#d7191c', 0.9),
        ('Secondary', '"fclass" IN (\'secondary\', \'tertiary\')',   '#fdae61', 0.6),
        ('Other',     'ELSE',                                        '#999999', 0.2)):
    symbol = QgsLineSymbol.createSimple({'color': color, 'width': str(width)})
    rule = QgsRuleBasedRenderer.Rule(symbol, filterExp=expr, label=label)
    root.appendChild(rule)

roads.setRenderer(QgsRuleBasedRenderer(root))
roads.triggerRepaint()

# save the style to a .qml file (in another project: roads.loadNamedStyle(path))
style_path = gpkg.replace('topic03_osm.gpkg', 'roads_by_class.qml')
print(roads.saveNamedStyle(style_path))

project.write(gpkg.replace('topic03_osm.gpkg', 'topic03.qgz'))
```

---

## 8. Exercises { #exercises }

Try on your own first. The solution is in the collapsed block. The code assumes that [`load_layers.py`](#data) has been run.

### Level 1 – attributes

**1.** How many pharmacies and how many ATMs are in the `pois` layer?

??? success "Solution"
    ```python
    for value in ('pharmacy', 'atm'):
        pois.selectByExpression(f'"fclass" = \'{value}\'')
        print(value, pois.selectedFeatureCount())
    pois.removeSelection()
    ```
    **Result:** pharmacy – 215, atm – 223.

**2.** Find the roads that have a speed limit given and above 60 km/h.

??? success "Solution"
    ```python
    roads.selectByExpression('"maxspeed" > 60')
    print(roads.selectedFeatureCount())
    roads.removeSelection()
    ```
    **Result:** 80 segments.

**3.** Print the 5 most populated villages.

??? success "Solution"
    ```python
    request = (QgsFeatureRequest()
               .setFilterExpression('"fclass" = \'village\'')
               .addOrderBy('"population"', ascending=False)
               .setLimit(5))
    for f in places.getFeatures(request):
        print(f['name'], f['population'])
    ```
    **Result:** წეროვანი (Tserovani) 7662, მარტყოფი (Martkopi) 7397, სადახლო (Sadakhlo) 7337, ყიზილ-აჯლო (Kizil-Ajlo) 7291, კარალეთი (Karaleti) 6028.

### Level 2 – spatial

**4.** Which municipalities have no `town` or `city` at all?

??? success "Solution"
    ```python
    admin.selectByExpression(
        '"fclass" = \'admin_level6\' AND NOT overlay_intersects(\'places\', '
        'filter:= "fclass" IN (\'town\', \'city\', \'national_capital\'))')
    print(admin.selectedFeatureCount())
    for f in admin.selectedFeatures():
        print(f['name'])
    admin.removeSelection()
    ```
    **Result:** 4 – Khelvachauri municipality and three units in the occupied territories, which OSM names in local languages.

**5.** How many hotels (`hotel`) lie inside the city-centre buildings?

??? success "Solution"
    ```python
    pois.selectByExpression('"fclass" = \'hotel\' AND overlay_intersects(\'buildings\')')
    print(pois.selectedFeatureCount())
    pois.removeSelection()
    ```
    **Result:** 114. `buildings` covers only the city centre.

### Level 3 – aggregation and saving

**6.** Which region has the most villages?

??? success "Solution"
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
    **Result:** იმერეთი (Imereti), 506.

**7.** Save a user expression "Bridges and tunnels", then read and use it from code.

??? success "Solution"
    ```python
    from qgis.gui import QgsExpressionTreeView
    QgsExpressionTreeView().saveToUserExpressions(
        'Bridges and tunnels', '"bridge" = \'T\' OR "tunnel" = \'T\'', 'Road structures')
    roads.selectByExpression(
        QgsSettings().value('expressions/user/Bridges and tunnels/expression'))
    print(roads.selectedFeatureCount())
    roads.removeSelection()
    ```
    **Result:** 380 segments.

### Level 4 – find the mistake

Each line has one mistake. Find it, explain it and fix it (use the [`check()` function](#syntax)).

```python
bad = [
    (places, "'fclass' = 'town'"),
    (places, '"name" = NULL'),
    (roads,  '"maxspeed" > 40 AND "fclass" = \'primary\' OR \'secondary\''),
    (pois,   '"fclass" = "cafe"'),
    (places, '"Population" > 1000 AND "fclass" IN \'town\', \'city\''),
]
```

??? success "Explanation"
    1. `'fclass'` is in single quotes, so it is text and not a field: the text `fclass` never equals `town` (0 features, no error). Correct: `"fclass" = 'town'`.
    2. `= NULL` is always "unknown". Correct: `"name" IS NULL`.
    3. `OR 'secondary'` is not a condition. Correct: `"maxspeed" > 40 AND "fclass" IN ('primary', 'secondary')`.
    4. `"cafe"` is read as a field. Correct: `'cafe'`.
    5. `IN` needs brackets: `IN ('town', 'city')`. (The capital `P` in the field name is not a mistake: QGIS ignores letter case in field names.)

---

## 9. Self-check test { #tests }

Interactive version: [the "PyQGIS Programming" quiz](../../../Quiz/index.md#pyqgis) → **6. Selecting and aggregating data**.

### Closed questions

**1.** Which expression is correct?<br>
a) `'fclass' = "town"` b) `"fclass" = 'town'` c) `fclass == town`

??? question "Answer"
    **b.** Double quotes are for a field, single quotes for text.

**2.** What does `selectByExpression` do if the expression has a syntax error?<br>
a) raises a Python exception b) selects nothing c) selects everything

??? question "Answer"
    **b.** So check it with `QgsExpression.hasParserError()`.

**3.** Which method changes the visible features of a layer without changing the file?<br>
a) `setSubsetString` b) `deleteSelectedFeatures` c) `materialize`

??? question "Answer"
    **a.**

**4.** In which language is a `setSubsetString` condition written?<br>
a) Python b) QGIS expression c) the SQL of the data source

??? question "Answer"
    **c.**

**5.** In `selectbylocation`, `PREDICATE: [6]` means:<br>
a) within b) disjoint c) crosses

??? question "Answer"
    **a.**

**6.** Why do we need `"population" > 0` when computing a mean?<br>
a) 0 means "unknown" in OSM b) because of negative numbers c) for speed

??? question "Answer"
    **a.**

**7.** `count("osm_id", group_by:="fclass")` returns for each feature:<br>
a) the number of all features in the layer b) the number of features in its own `fclass` group c) 1

??? question "Answer"
    **b.**

**8.** Which function computes an aggregate over **another** layer?<br>
a) `sum()` b) `aggregate()` c) `coalesce()`

??? question "Answer"
    **b.**

**9.** Why don't we measure distance directly in EPSG:4326?<br>
a) the unit is degrees b) QGIS cannot measure c) the file gets damaged

??? question "Answer"
    **a.**

**10.** A spatial index returns:<br>
a) exactly intersecting features b) candidates by bounding box c) distances

??? question "Answer"
    **b.** That is why an additional exact test is needed.

**11.** Where is a user expression stored?<br>
a) in a shapefile b) in the QGIS profile c) in a GeoPackage

??? question "Answer"
    **b.** Export it to JSON to share it.

**12.** What is the difference between a virtual and an ordinary field?<br>
a) a virtual field is not written to the file and is computed every time b) a virtual field is text only c) there is no difference

??? question "Answer"
    **a.**

### Open questions

1. Compare `selectByExpression`, `getFeatures(QgsFeatureRequest)` and `setSubsetString`. When would you choose each, and why?
2. Why can a conclusion drawn from the sum of the OSM `population` field be wrong? What would you do to check the result?
3. Explain how a spatial index speeds up a selection.

### Practical (5–10 minutes each)

1. Select the `town` settlements of Adjara and save them to a separate GeoPackage.
2. Count the POIs by `fclass` and print the top ten.
3. Write your own function `road_group(fclass)` that returns `'main'`, `'local'` or `'pedestrian'`, and use it in a rule-based style.

---

## 10. Using AI to debug expressions { #ai }

An AI assistant is good at explaining an error message and the syntax (quotes, field names, operators, types). In a graded assignment use it **only if the assignment explicitly allows it**.

A good request includes the context:

```text
QGIS 3.44. Layer roads, fields: fclass (String), maxspeed (Integer, 0 = unknown).
Expression: "maxspeed" > 40 AND "fclass" = 'primary' OR 'secondary'
I want only primary/secondary roads with a limit above 40, but I get something else.
Explain what is wrong.
```

Then **always verify**:

- [ ] the expression passes `check()`;
- [ ] the number of results makes sense (compare with the Statistics Panel);
- [ ] you looked at a few selected features in the attribute table;
- [ ] you can explain every part of it.

In your work, state the tool you used, the main request and how you verified the result.

---

## Further reading

- [QGIS documentation: Expressions](https://docs.qgis.org/latest/en/docs/user_manual/expressions/expression.html)
- [PyQGIS Cookbook: Using Vector Layers](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/vector.html)
- [Variations of spatial selection](PyQGIS_Spatial_Selection.md)
- [Calculations in the attribute table](PyQGIS_Calc_Attrib_Expressions.md)
