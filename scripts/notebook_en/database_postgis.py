MD = {}
MD[0] = r'''
# Working with a database from PyQGIS (PostGIS)

In this notebook we load data about Georgia into a **PostGIS** database and manage it from Python:

1. connecting to the database and loading layers;
2. SQL queries: attribute, spatial, aggregation;
3. a query result as a QGIS layer, with symbology;
4. changing geometry and the coordinate system;
5. export and automation.

```mermaid
flowchart LR
    A[GeoPackage + CSV] -->|import| B[(PostGIS)]
    B -->|SQL| C[Result]
    C -->|uri.setDataSource| D[QGIS layer]
    D --> E[Symbology]
    D --> F[GeoPackage / GeoJSON / CSV]
```
'''
MD[1] = r'''
## Data sources

| Data | Source | Link |
|---|---|---|
| Population (municipalities, regions) | **Primary source: National Statistics Office of Georgia (Geostat)**, 2024 Population Census (14 Nov 2024) | [Table (XLSX)](https://www.geostat.ge/media/80611/2.-Population-of-Georgia-by-self-governed-units,-urban-rural-settlements-and-sex.xlsx), [final census results (PDF)](https://www.geostat.ge/media/78282/2024-Population-and-Agricultural-Census-of-Georgia-Finalized-results.pdf) |
| Boundaries, roads, rivers, hospitals | © OpenStreetMap contributors ([ODbL](https://www.openstreetmap.org/copyright)), extract of 2026-10-13 | [Geofabrik: Georgia](https://download.geofabrik.de/europe/georgia.html) |

The boundaries are processed for teaching use: Abkhazia and Shida Kartli are integral parts of the territory of Georgia.

**Documentation:** [PostGIS](https://postgis.net/documentation/), [PyQGIS Developer Cookbook](https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/), [Processing algorithms](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/).

**Installation:** [setting up Jupyter Notebook and the QGIS plugin](../installation/).
'''
MD[2] = r'''
## Preparing the environment

You need a **running PostgreSQL + PostGIS**. If you do not have one, the shortest way is Docker:

```bash
docker run -d --name gis-postgis -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=gisdb -p 127.0.0.1:5432:5432 postgis/postgis:17-3.5
```

On Windows you can use the PostgreSQL installer and add PostGIS from **Stack Builder**, then create the database `gisdb`.

Run the notebook in a standalone **JupyterLab** that can see QGIS's Python (see the [installation page](../installation/)) or in the QGIS **Notebook** plugin.

> This notebook does not run in Binder online: there is no database server there.
'''
MD[3] = r'''
## Connection settings

Do not write passwords into code when the database is real. Here the settings are read from environment variables; the defaults match the practice container above.
'''
MD[6] = r'''
## 1. Connecting

`QgsDataSourceUri` describes a connection, and `createConnection()` returns an object with which we run SQL.
'''
MD[8] = r'''> `DROP SCHEMA ... CASCADE` deletes **only** the `geo` schema, so that the notebook can be run again. Do not use a schema with this name for your own data.'''
MD[10] = r'''
## 2. Loading the data

We use the files of the [buffer notebook](../buffer_dissolve_clip_ipyleaflet/) (OpenStreetMap, © contributors, ODbL; Geostat 2024 census).
'''
MD[12] = r'''`QgsVectorLayerExporter.exportLayer()` writes a layer into a database table. We give it the schema, table name, geometry column (`geom`) and primary key (`id`).'''
MD[14] = r'''
### The CSV table with SQL

An attribute-only table (no geometry) is created directly with SQL. `QgsExpression.quotedString()` quotes text values safely: gluing them by hand is an SQL injection risk. We also switch the names to English here.
'''
MD[16] = r'''
## 3. SQL queries

### 3.1 Attributes: `WHERE`, `ORDER BY`, `LIMIT`
'''
MD[18] = r'''
### 3.2 Join and area

For a `geometry` in EPSG:4326 area comes out in degrees. `geom::geography` gives **metres** on the Earth's surface.
'''
MD[20] = r'''
### 3.3 Spatial join: `ST_Contains`, `ST_Intersects`

How many hospitals are in each region (according to OSM)? `LEFT JOIN` keeps regions without hospitals in the list.
'''
MD[22] = r'''
### 3.4 Distance: `ST_DWithin`

For which municipalities is the nearest hospital more than 10 km from the "inner point" (`ST_PointOnSurface`)? `ST_DWithin` can use the index and on `geography` takes distance in metres.
'''
MD[24] = r'''
### 3.5 Aggregation: road length by region

`ST_Intersection` cuts a road at the region boundary, and `ST_Length(...::geography)` measures the length.
'''
MD[26] = r'''### 3.6 Checking the index: `EXPLAIN`'''
MD[28] = r'''
## 4. A query result as a QGIS layer

`setDataSource('', '(SELECT ...)', 'geom', '', 'id')` uses a query in parentheses instead of a table name. A **unique** integer field (`id`) is required.

Let us cover the occupied territories too: even without data the polygon must be visible.
'''
MD[30] = r'''
## 5. Symbology

### Graduated (numeric field)

Each `QgsRendererRange` is one class: lower and upper limit, symbol, label.
'''
MD[32] = r'''`QgsMapRendererParallelJob` draws the map as an image. In the list of layers the **first one is on top**.'''
MD[34] = r'''### Categorised (text field)'''
MD[36] = r'''
## 6. Changing geometry

### 6.1 With SQL: a new column and `UPDATE`

We do not damage the original geometry: the simplified one goes into a separate column.
'''
MD[38] = r'''
### 6.2 With PyQGIS: an editing session

`startEditing()` → change → `commitChanges()`. On error `rollBack()` cancels everything. To edit, the layer must be loaded from a table (a query layer is read-only).
'''
MD[40] = r'''
## 7. Changing the coordinate system

| Function | What it does |
|---|---|
| `ST_Transform(geom, 32638)` | **recalculates** the coordinates into a new system |
| `ST_SetSRID(geom, 4326)` | only changes the **label**; the coordinates stay |
| `native:reprojectlayer` | QGIS algorithm; produces a new layer |

A `VIEW` keeps the reprojected version as a query: the data is not duplicated.
'''
MD[43] = r'''## 8. Export'''
MD[45] = r'''
## 9. Automation: a file and a map per region

One function and a loop do work that would otherwise be repeated 12 times by hand.
'''
MD[47] = r'''
## 10. Saving the connection in QGIS

A saved connection appears in the QGIS **Browser** panel (`PostGIS → gisdb`). The password is **not** stored here.
'''
MD[49] = r'''
## Exercises

**Main task:** write SQL queries with PyQGIS on PostGIS spatial data, symbolise the layer, change geometry and coordinate system, export and automate.

1. Find the 5 municipalities with the largest urban population share.
2. Calculate river length in kilometres for every region.
3. Find hospitals more than 2 km from a main road (`NOT EXISTS` + `ST_DWithin`).
4. Create a `VIEW` with municipality centroids (`ST_PointOnSurface`) and draw points by population.
5. Add a PNG map per region to the function of part 9.

## Check yourself

<details>
<summary>What is the difference between geometry and geography?</summary>

`geometry` calculates on a plane in the units of the coordinate system (degrees in 4326); `geography` calculates on the Earth's surface and answers in metres.

</details>

<details>
<summary>What is a GiST index for?</summary>

The spatial index quickly picks candidates by bounding box, so the exact test is not needed for every feature.

</details>

<details>
<summary>What is the difference between ST_Transform and ST_SetSRID?</summary>

`ST_Transform` recalculates coordinates; `ST_SetSRID` only changes the statement of which system they are in.

</details>

<details>
<summary>Why does a query layer need a unique field?</summary>

QGIS identifies features by it; with repeated values selection and attributes get mixed up.

</details>
'''
RENAME = '''sql(f'INSERT INTO {SCHEMA}.population VALUES {values}')

# English names of municipalities and regions for all queries and maps below
with open(DATA / 'geostat_population_2024.csv', encoding='utf-8') as f:
    names = {r['name']: r['name_en'] for r in csv.DictReader(f)}
REGION_EN = {'თბილისი': 'Tbilisi', 'აჭარა': 'Adjara', 'გურია': 'Guria', 'იმერეთი': 'Imereti', 'კახეთი': 'Kakheti',
             'მცხეთა-მთიანეთი': 'Mtskheta-Mtianeti', 'რაჭა-ლეჩხუმი და ქვემო სვანეთი': 'Racha-Lechkhumi and Kvemo Svaneti',
             'სამეგრელო-ზემო სვანეთი': 'Samegrelo-Zemo Svaneti', 'სამცხე-ჯავახეთი': 'Samtskhe-Javakheti',
             'ქვემო ქართლი': 'Kvemo Kartli', 'აჭარის ავტონომიური რესპუბლიკა': 'Adjara', 'აფხაზეთის ავტონომიური რესპუბლიკა': 'Abkhazia',
             'შიდა ქართლი': 'Shida Kartli', 'აფხაზეთი': 'Abkhazia'}

def rename(table, mapping):
    pairs = ', '.join(f'({QgsExpression.quotedString(a)}, {QgsExpression.quotedString(b)})'
                      for a, b in mapping.items())
    sql(f'UPDATE {SCHEMA}.{table} t SET name = v.en FROM (VALUES {pairs}) v(ka, en) WHERE t.name = v.ka')

rename('municipalities', names)
rename('population', names)
rename('regions', REGION_EN)'''
KEEP = {'თბილისი', 'აჭარა', 'გურია', 'იმერეთი', 'კახეთი', 'მცხეთა-მთიანეთი', 'რაჭა-ლეჩხუმი და ქვემო სვანეთი',
        'სამეგრელო-ზემო სვანეთი', 'სამცხე-ჯავახეთი', 'ქვემო ქართლი', 'შიდა ქართლი', 'აფხაზეთი',
        'აჭარის ავტონომიური რესპუბლიკა', 'აფხაზეთის ავტონომიური რესპუბლიკა'}
CODE = {
    5: [('# მხოლოდ სასწავლო კონტეინერი', '# practice container only'), ('# ყველაფერს ცალკე სქემაში ვქმნით', '# everything goes into a separate schema')],
    7: [('"""SQL-ის შესრულება; აბრუნებს სტრიქონების სიას."""', '"""Run SQL; returns a list of rows."""'),
        ('"""SELECT-ის შედეგი ცხრილის სახით."""', '"""Print a SELECT result as a table."""'),
        ("print('(შედეგი ცარიელია)')", "print('(empty result)')")],
    13: [('# სივრცითი ინდექსის გარეშე დიდ ცხრილზე სივრცითი მოთხოვნა ნელია', '# without a spatial index, spatial queries on a large table are slow')],
    15: [("sql(f'INSERT INTO {SCHEMA}.population VALUES {values}')", RENAME)],
    31: [('# რეგიონები ფონად: ნაცრისფერი იქ, სადაც მუნიციპალური მონაცემი არ არის', '# regions as background: grey where there is no municipal data')],
    33: [('# ექსტენტი რეგიონებისა (გადაპროექტებული), მცირე მინდვრით', '# extent of the regions (reprojected) with a small margin'),
         ('# QGIS-ის Notebook plugin: სურათს ცალკე ფანჯარაში ვხსნით', '# QGIS Notebook plugin: open the image in a separate window')],
    39: [('# დაახლოებით 80 მ აღმოსავლეთით', '# about 80 m to the east'), ("print('იყო :', before)", "print('before:', before)"),
         ("print('გახდა:',", "print('after :',"), ('# ვაბრუნებთ საწყის მდგომარეობას', '# restore the original state')],
    42: [('# იგივე QGIS-ის ალგორითმით: შედეგი დროებითი შრეა', '# the same with a QGIS algorithm: the result is a temporary layer')],
    46: [("print(f\"\\n{'რეგიონი':38}{'კმ²':>8}{'საავადმყ.':>11}{'გზის ობ.':>10}\")", "print(f\"\\n{'Region':38}{'km²':>8}{'Hospitals':>11}{'Roads':>10}\")")],
}
