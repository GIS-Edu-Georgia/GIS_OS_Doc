# 📝 Assignment 3

**Required topics:** [Attribute selection](../PyQGIS_topics/PyQGIS_SQL_Spatial_Selection.md), [Deleting](../PyQGIS_topics/PyQGIS_Obj_delete.md), [Vector geoprocessing](../PyQGIS_topics/PyQGIS_Vector_Processing.md), [Coordinate conversion](../PyQGIS_topics/PyQGIS_coordinates.md), [Calculations in the table](../PyQGIS_topics/PyQGIS_Calc_Attrib_Expressions.md)

**Data:** `sample_data/practice/osm/` (`gis_osm_protected_areas_a_free_1`, `gis_osm_places_free_1`; OpenStreetMap, EPSG:4326). All OSM layers in one archive: [`OSM_shp_PyQGIS.zip`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/osm-data-v1/OSM_shp_PyQGIS.zip)

Here and in the following solutions the [general helper code](index.md#solutions) is used.

!!! danger "Required: work on a copy"
    Deleting features and adding fields happen **directly in the file**. Before you start, copy the layers (`.shp`, `.shx`, `.dbf`, `.prj`, `.cpg`) into your `shp` folder and work only on the copy.

---

## Part 1 (folder: `part_1`)

1. From `gis_osm_protected_areas_a_free_1`, select all features where `fclass` is **"nature_reserve"** and export them to `shp` as `gis_osm_protected_areas_nature_reserve.shp`. Repeat the same for **"national_park"**: `gis_osm_protected_areas_national_park.shp`.
2. Merge `gis_osm_protected_areas_nature_reserve.shp` and `gis_osm_protected_areas_national_park.shp` into one shapefile, `osm_protected_areas_national_park_nature_reserve.shp`.
3. Delete the features where `fclass` is **"iucn_4"** from the `gis_osm_protected_areas_a_free_1` layer.

??? success "Solution 1.1"
    ```python
    prot = QgsVectorLayer(base + '/shp/gis_osm_protected_areas_a_free_1.shp', 'protected_areas', 'ogr')
    QgsProject.instance().addMapLayer(prot)

    for fc in ['nature_reserve', 'national_park']:
        prot.selectByExpression('"fclass" = \'%s\'' % fc)
        print(fc, prot.selectedFeatureCount())
        processing.run('native:saveselectedfeatures', {'INPUT': prot,
            'OUTPUT': base + '/part_1/gis_osm_protected_areas_%s.shp' % fc})
    prot.removeSelection()
    ```
    **Expected result:** `nature_reserve` – 53 features, `national_park` – 39 features (the layer has 120 in total).

??? success "Solution 1.2"
    ```python
    result = processing.run('native:mergevectorlayers', {
        'LAYERS': [base + '/part_1/gis_osm_protected_areas_nature_reserve.shp',
                   base + '/part_1/gis_osm_protected_areas_national_park.shp'],
        'CRS': None,
        'OUTPUT': base + '/part_1/osm_protected_areas_national_park_nature_reserve.shp'})

    merged = QgsVectorLayer(result['OUTPUT'], 'merged', 'ogr')
    print(merged.featureCount())                      # 92
    ```
    > `native:mergevectorlayers` adds two fields to the result: `layer` (which layer the feature came from) and `path` (the source file path). Both layers are in the same CRS (EPSG:4326), so `'CRS': None` is enough.

    **Expected result:** 92 features (53 + 39).

??? success "Solution 1.3"
    ```python
    prot.selectByExpression('"fclass" = \'iucn_4\'')
    print(prot.selectedFeatureCount(), 'to delete')

    prot.startEditing()
    prot.deleteSelectedFeatures()
    prot.commitChanges()
    print(prot.featureCount(), 'left')
    ```
    **Expected result:** 11 of the 120 features are deleted (109 remain).

---

## Part 2 (folder: `part_2`)

1. Load the point layer `gis_osm_places_free_1` and export the features where `fclass` is **"city"** to `shp` as `gis_osm_places_city.shp`.
2. Check the coordinate reference system of `gis_osm_places_city.shp`. Calculate `lat`, `long` and `X`, `Y` for this layer. If the coordinate system needs to be changed, make a copy of the layer, `gis_osm_places_city1.shp`.

    > For this particular task you may **use AI** in addition to the template script.

3. Export all four coordinates from the attribute table into one table.

    > You may use any **AI**.

??? success "Solution 2.1"
    ```python
    places = QgsVectorLayer(base + '/shp/gis_osm_places_free_1.shp', 'places', 'ogr')
    QgsProject.instance().addMapLayer(places)

    places.selectByExpression('"fclass" = \'city\'')
    print(places.selectedFeatureCount())              # 8
    processing.run('native:saveselectedfeatures', {'INPUT': places,
        'OUTPUT': base + '/part_2/gis_osm_places_city.shp'})
    places.removeSelection()
    ```
    > Tbilisi is not in this list: its `fclass` is `national_capital`, not `city`.

    **Expected result:** 8 cities – Batumi, Poti, Rustavi, Kutaisi, Telavi, Zugdidi, Gori and Sokhumi.

??? success "Solution 2.2"
    The layer's CRS is **EPSG:4326** (geographic, degrees). `lat`/`long` come straight from the geometry, while `X`/`Y` in metres exist only in a projected CRS, so we make the copy in **UTM 38N** (EPSG:32638).
    ```python
    from qgis.PyQt.QtCore import QVariant

    city = QgsVectorLayer(base + '/part_2/gis_osm_places_city.shp', 'city', 'ogr')
    print(city.crs().authid())                        # EPSG:4326

    # 1) lat / long – in degrees, on the layer itself
    city.dataProvider().addAttributes([QgsField('lat', QVariant.Double, len=10, prec=6),
                                       QgsField('long', QVariant.Double, len=10, prec=6)])
    city.updateFields()
    ilat = city.fields().lookupField('lat')
    ilon = city.fields().lookupField('long')

    city.startEditing()
    for f in city.getFeatures():
        p = f.geometry().asPoint()                    # x = longitude, y = latitude
        city.changeAttributeValue(f.id(), ilat, round(p.y(), 6))
        city.changeAttributeValue(f.id(), ilon, round(p.x(), 6))
    city.commitChanges()

    # 2) a copy in UTM 38N (the lat/long fields are copied too)
    result = processing.run('native:reprojectlayer', {'INPUT': city,
        'TARGET_CRS': QgsCoordinateReferenceSystem('EPSG:32638'),
        'OUTPUT': base + '/part_2/gis_osm_places_city1.shp'})
    city1 = QgsVectorLayer(result['OUTPUT'], 'city1', 'ogr')

    # 3) X / Y – in metres, on the copy
    city1.dataProvider().addAttributes([QgsField('X', QVariant.Double, len=12, prec=2),
                                        QgsField('Y', QVariant.Double, len=12, prec=2)])
    city1.updateFields()
    ix = city1.fields().lookupField('X')
    iy = city1.fields().lookupField('Y')

    city1.startEditing()
    for f in city1.getFeatures():
        p = f.geometry().asPoint()
        city1.changeAttributeValue(f.id(), ix, round(p.x(), 2))
        city1.changeAttributeValue(f.id(), iy, round(p.y(), 2))
    city1.commitChanges()
    ```
    > The cities lie in two UTM zones: west of 42°E (Batumi, Poti, Zugdidi, Sokhumi) the zone is 37N, east of it 38N. One layer must have one CRS, so 38N is used here for every city; the distortion is slightly larger for the western cities.

??? success "Solution 2.3"
    ```python
    opts = QgsVectorFileWriter.SaveVectorOptions()
    opts.driverName = 'CSV'
    opts.fileEncoding = 'UTF-8'
    opts.attributes = [city1.fields().lookupField(n)
                       for n in ('name', 'lat', 'long', 'X', 'Y')]
    QgsVectorFileWriter.writeAsVectorFormatV3(
        city1, base + '/part_2/city_coordinates.csv',
        QgsProject.instance().transformContext(), opts)
    ```
    > `opts.attributes` chooses which columns go into the table. `UTF-8` is needed for the Georgian names to come out correctly.

    **Expected result** (`city_coordinates.csv`):
    ```text
    name,lat,long,X,Y
    ბათუმი,41.650950,41.636009,219865.87,4616491.57
    ფოთი,42.141614,41.674803,225210.90,4670852.97
    რუსთავი,41.543090,45.011280,500940.87,4599048.12
    ქუთაისი,42.271608,42.705447,310775.96,4682482.60
    თელავი,41.919722,45.470317,538999.49,4640970.06
    ზუგდიდი,42.507212,41.871689,242977.04,4710837.44
    Аҟəа,43.003134,41.019661,175567.16,4768855.28
    გორი,41.981847,44.111781,426418.60,4648142.23
    ```
    > The names are the Georgian names from OSM; Sokhumi's name in OSM is in Abkhaz (`Аҟəа`).
