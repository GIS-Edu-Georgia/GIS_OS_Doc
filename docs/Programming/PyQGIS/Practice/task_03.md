# 📝 დავალება 3

**საჭირო თემები:** [ატრიბუტული მონიშვნები](../PyQGIS_topics/PyQGIS_SQL_Spatial_Selection.md), [წაშლა](../PyQGIS_topics/PyQGIS_Obj_delete.md), [ვექტორის გეოდამუშავება](../PyQGIS_topics/PyQGIS_Vector_Processing.md), [კოორდინატების კონვერტაცია](../PyQGIS_topics/PyQGIS_coordinates.md), [გაანგარიშებები ცხრილში](../PyQGIS_topics/PyQGIS_Calc_Attrib_Expressions.md)

**მონაცემები:** `sample_data/practice/osm/` (`gis_osm_protected_areas_a_free_1`, `gis_osm_places_free_1`; OpenStreetMap, EPSG:4326). ყველა OSM შრე ერთ არქივად: [`OSM_shp_PyQGIS.zip`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/osm-data-v1/OSM_shp_PyQGIS.zip)

აქ და შემდეგ ამოხსნებში გამოიყენება [ზოგადი დამხმარე კოდი](index.md#solutions).

!!! danger "სავალდებულოა: იმუშავეთ ასლზე"
    ობიექტების წაშლა და ველების დამატება ხდება **პირდაპირ ფაილში**. სანამ დაიწყებთ, დააკოპირეთ შრეები (`.shp`, `.shx`, `.dbf`, `.prj`, `.cpg`) თქვენს `shp` საქაღალდეში და მუშაობა მხოლოდ ასლზე აწარმოეთ.

---

## ნაწილი 1 (საქაღალდე: `part_1`)

1. `gis_osm_protected_areas_a_free_1`-დან მონიშნეთ ყველა ობიექტი, სადაც `fclass` არის **"nature_reserve"**, და გაიტანეთ `shp`-ში სახელით `gis_osm_protected_areas_nature_reserve.shp`. გაიმეორეთ იგივე **"national_park"**-ზე: `gis_osm_protected_areas_national_park.shp`.
2. გააერთიანეთ `gis_osm_protected_areas_nature_reserve.shp` და `gis_osm_protected_areas_national_park.shp` ერთ შეიპფაილად `osm_protected_areas_national_park_nature_reserve.shp`.
3. `gis_osm_protected_areas_a_free_1` შრიდან წაშალეთ ობიექტები, სადაც `fclass` არის **"iucn_4"**.

??? success "ამოხსნა 1.1"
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
    **მოსალოდნელი შედეგი:** `nature_reserve` – 53 ობიექტი, `national_park` – 39 ობიექტი (შრეში სულ 120-ია).

??? success "ამოხსნა 1.2"
    ```python
    result = processing.run('native:mergevectorlayers', {
        'LAYERS': [base + '/part_1/gis_osm_protected_areas_nature_reserve.shp',
                   base + '/part_1/gis_osm_protected_areas_national_park.shp'],
        'CRS': None,
        'OUTPUT': base + '/part_1/osm_protected_areas_national_park_nature_reserve.shp'})

    merged = QgsVectorLayer(result['OUTPUT'], 'merged', 'ogr')
    print(merged.featureCount())                      # 92
    ```
    > `native:mergevectorlayers` შედეგს ამატებს ორ ველს: `layer` (საიდან მოვიდა ობიექტი) და `path` (წყარო ფაილის ბილიკი). ორივე შრე ერთ CRS-შია (EPSG:4326), ამიტომ `'CRS': None` საკმარისია.

    **მოსალოდნელი შედეგი:** 92 ობიექტი (53 + 39).

??? success "ამოხსნა 1.3"
    ```python
    prot.selectByExpression('"fclass" = \'iucn_4\'')
    print(prot.selectedFeatureCount(), 'წასაშლელი')

    prot.startEditing()
    prot.deleteSelectedFeatures()
    prot.commitChanges()
    print(prot.featureCount(), 'დარჩა')
    ```
    **მოსალოდნელი შედეგი:** 120 ობიექტიდან წაიშლება 11 (დარჩება 109).

---

## ნაწილი 2 (საქაღალდე: `part_2`)

1. შემოიტანეთ წერტილოვანი შრე `gis_osm_places_free_1` და ექსპორტით გაიტანეთ ობიექტები, სადაც `fclass` არის **"city"**, `shp`-ში სახელით `gis_osm_places_city.shp`.
2. შეამოწმეთ `gis_osm_places_city.shp`-ის საკოორდინატო სისტემა. გამოიანგარიშეთ ამ შრეზე `lat`, `long` და `X`, `Y`. თუ საჭიროა საკოორდინატო სისტემის შეცვლა, გააკეთეთ შრის ასლი `gis_osm_places_city1.shp`.

    > ამ კონკრეტულ დავალებაზე შაბლონის სკრიპტის გარდა შეგიძლიათ **AI-ს გამოყენება**.

3. ოთხივე კოორდინატი ატრიბუტული ცხრილიდან ექსპორტით გაიტანეთ ერთ ცხრილში.

    > შეგიძლიათ რომელიმე **AI-ს გამოყენება**.

??? success "ამოხსნა 2.1"
    ```python
    places = QgsVectorLayer(base + '/shp/gis_osm_places_free_1.shp', 'places', 'ogr')
    QgsProject.instance().addMapLayer(places)

    places.selectByExpression('"fclass" = \'city\'')
    print(places.selectedFeatureCount())              # 8
    processing.run('native:saveselectedfeatures', {'INPUT': places,
        'OUTPUT': base + '/part_2/gis_osm_places_city.shp'})
    places.removeSelection()
    ```
    > თბილისი ამ სიაში არ მოხვდება: მისი `fclass` არის `national_capital` და არა `city`.

    **მოსალოდნელი შედეგი:** 8 ქალაქი – ბათუმი, ფოთი, რუსთავი, ქუთაისი, თელავი, ზუგდიდი, გორი და სოხუმი.

??? success "ამოხსნა 2.2"
    შრის CRS არის **EPSG:4326** (გეოგრაფიული, გრადუსები). `lat`/`long` პირდაპირ გეომეტრიიდან მოდის, ხოლო `X`/`Y` მეტრებში მხოლოდ პროექციულ CRS-შია, ამიტომ ასლს ვაკეთებთ **UTM 38N**-ში (EPSG:32638).
    ```python
    from qgis.PyQt.QtCore import QVariant

    city = QgsVectorLayer(base + '/part_2/gis_osm_places_city.shp', 'city', 'ogr')
    print(city.crs().authid())                        # EPSG:4326

    # 1) lat / long – გრადუსებში, თავად შრეზე
    city.dataProvider().addAttributes([QgsField('lat', QVariant.Double, len=10, prec=6),
                                       QgsField('long', QVariant.Double, len=10, prec=6)])
    city.updateFields()
    ilat = city.fields().lookupField('lat')
    ilon = city.fields().lookupField('long')

    city.startEditing()
    for f in city.getFeatures():
        p = f.geometry().asPoint()                    # x = გრძივი, y = გრძედი
        city.changeAttributeValue(f.id(), ilat, round(p.y(), 6))
        city.changeAttributeValue(f.id(), ilon, round(p.x(), 6))
    city.commitChanges()

    # 2) ასლი UTM 38N-ში (lat/long ველები ასლშიც გადავა)
    result = processing.run('native:reprojectlayer', {'INPUT': city,
        'TARGET_CRS': QgsCoordinateReferenceSystem('EPSG:32638'),
        'OUTPUT': base + '/part_2/gis_osm_places_city1.shp'})
    city1 = QgsVectorLayer(result['OUTPUT'], 'city1', 'ogr')

    # 3) X / Y – მეტრებში, ასლზე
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
    > ქალაქები ორ UTM ზონაშია: 42°E-ზე დასავლეთით (ბათუმი, ფოთი, ზუგდიდი, სოხუმი) ზონა 37N-ია, აღმოსავლეთით – 38N. ერთ შრეში ერთი CRS უნდა იყოს, ამიტომ აქ ყველა ქალაქისთვის 38N გამოიყენება; დასავლეთის ქალაქებზე დამახინჯება ოდნავ მეტია.

??? success "ამოხსნა 2.3"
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
    > `opts.attributes` ირჩევს, რომელი სვეტები გავიდეს ცხრილში. ქართული სახელები რომ სწორად გამოჩნდეს, საჭიროა `UTF-8`.

    **მოსალოდნელი შედეგი** (`city_coordinates.csv`):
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
    > სოხუმის სახელი OSM-ში აფხაზურადაა (`Аҟəа`).
