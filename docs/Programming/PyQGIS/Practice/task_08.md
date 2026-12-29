# 📝 დავალება 8

**საჭირო თემები:** [QGIS ბრძანება და ავტომატიზაცია](../PyQGIS_topics/PyQGIS_Processing_Automation.md), [კოდის შემოწმება](../PyQGIS_topics/PyQGIS_Debugging.md), [ვექტორის გეოდამუშავება](../PyQGIS_topics/PyQGIS_Vector_Processing.md)

**მონაცემები:** რეგიონები, მთავარი გზები (motorway, trunk, primary) და მდინარეები (© OpenStreetMap contributors, ODbL).

**ჩამოსატვირთი ფაილები:**

- [`topic06_data.zip`](../sample_data/topic_06/topic06_data.zip){ download }: `topic06.gpkg` და `geostat_population_2024.csv`. ამოაარქივეთ სამუშაო საქაღალდის `data` ქვესაქაღალდეში.

ამოხსნებში `base` სამუშაო საქაღალდეა ([ზოგადი დამხმარე კოდი](index.md#solutions)). ნაბიჯები ერთმანეთზეა დამოკიდებული, ამიტომ გაუშვით რიგითობით, ერთსა და იმავე კონსოლში.

---

## ნაწილი 1 (საქაღალდე: `part_1`)

1. ციკლით, ხელით გამეორების გარეშე: თითოეული რეგიონის საზღვრით მოჭერით გზები და მდინარეები და შეინახეთ `part_1/regions` საქაღალდეში ლათინური სახელებით (მაგ. `Kakheti_roads.gpkg`).
2. შექმენით `report.csv`: რეგიონი, ფართობი (კმ²), გზების სიგრძე, მდინარეების სიგრძე და გზების სიმჭიდროვე (კმ/კმ²).

??? success "ამოხსნა 1.1"
    ```python
    import os

    gpkg = base + '/data/topic06.gpkg'
    utm = QgsCoordinateReferenceSystem('EPSG:32638')
    LATIN = {
        'აფხაზეთის ავტონომიური რესპუბლიკა': 'Abkhazia', 'აჭარის ავტონომიური რესპუბლიკა': 'Adjara',
        'გურია': 'Guria', 'თბილისი': 'Tbilisi', 'იმერეთი': 'Imereti', 'კახეთი': 'Kakheti',
        'მცხეთა-მთიანეთი': 'Mtskheta_Mtianeti', 'რაჭა-ლეჩხუმი და ქვემო სვანეთი': 'Racha',
        'სამეგრელო-ზემო სვანეთი': 'Samegrelo', 'სამცხე-ჯავახეთი': 'Samtskhe_Javakheti',
        'ქვემო ქართლი': 'Kvemo_Kartli', 'შიდა ქართლი': 'Shida_Kartli'}

    regions = QgsVectorLayer(gpkg + '|layername=regions', 'regions', 'ogr')
    os.makedirs(base + '/part_1/regions', exist_ok=True)

    def to_utm(source):
        return processing.run('native:reprojectlayer', {
            'INPUT': source, 'TARGET_CRS': utm, 'OUTPUT': 'memory:'})['OUTPUT']

    lines = {name: to_utm(f'{gpkg}|layername={name}') for name in ('roads', 'rivers')}
    regions_utm = to_utm(regions)

    clipped = {}
    for region in regions_utm.getFeatures():
        latin = LATIN[region['name']]
        regions_utm.selectByIds([region.id()])
        one = processing.run('native:saveselectedfeatures', {
            'INPUT': regions_utm, 'OUTPUT': 'memory:'})['OUTPUT']
        for name, layer in lines.items():
            path = f'{base}/part_1/regions/{latin}_{name}.gpkg'
            processing.run('native:clip', {'INPUT': layer, 'OVERLAY': one, 'OUTPUT': path})
            clipped[latin, name] = path
        print(latin, 'OK')
    regions_utm.removeSelection()
    ```

??? success "ამოხსნა 1.2"
    ```python
    import csv

    def total_km(path):
        layer = QgsVectorLayer(path, 'clip', 'ogr')
        return sum(f.geometry().length() for f in layer.getFeatures()) / 1000

    with open(base + '/part_1/report.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['region', 'area_km2', 'roads_km', 'rivers_km', 'road_km_per_km2'])
        for region in regions_utm.getFeatures():
            latin = LATIN[region['name']]
            area = region.geometry().area() / 1_000_000
            roads = total_km(clipped[latin, 'roads'])
            rivers = total_km(clipped[latin, 'rivers'])
            writer.writerow([region['name'], round(area, 1), round(roads, 1), round(rivers, 1), round(roads / area, 3)])
    ```

---

## ნაწილი 2 (საქაღალდე: `part_2`)

1. დაწერეთ Processing ბრძანება `line_density`: იღებს პოლიგონურ და ხაზოვან შრეს და პოლიგონებს ამატებს ველებს `length_km`, `lines` და `km_per_km2`. შეინახეთ `line_density.py` და დაამატეთ Toolbox-ში (**Add Script to Toolbox…**).
2. გაუშვით კონსოლიდან `processing.run`-ით გზებისა და მდინარეებისთვის და დაბეჭდეთ ყველაზე მაღალი სიმჭიდროვის რეგიონი.
3. შედეგი შეადარეთ `report.csv`-ს. თუ რიცხვები არ ემთხვევა, იპოვეთ მიზეზი.

??? success "ამოხსნა 2.1"
    ```python
    from qgis import processing
    from qgis.core import (QgsCoordinateReferenceSystem, QgsProcessing, QgsProcessingAlgorithm,
                           QgsProcessingException, QgsProcessingParameterFeatureSink,
                           QgsProcessingParameterFeatureSource)


    class LineDensity(QgsProcessingAlgorithm):
        def name(self):
            return 'line_density'

        def displayName(self):
            return 'Line density in polygons'

        def createInstance(self):
            return LineDensity()

        def shortHelpString(self):
            return 'Adds length_km, lines (count) and km_per_km2 to every polygon. Measured in UTM 38N.'

        def initAlgorithm(self, config=None):
            self.addParameter(QgsProcessingParameterFeatureSource(
                'POLYGONS', 'Polygons', [QgsProcessing.TypeVectorPolygon]))
            self.addParameter(QgsProcessingParameterFeatureSource(
                'LINES', 'Lines', [QgsProcessing.TypeVectorLine]))
            self.addParameter(QgsProcessingParameterFeatureSink('OUTPUT', 'Density'))

        def processAlgorithm(self, parameters, context, feedback):
            def run(algorithm, **params):
                result = processing.run(algorithm, params, context=context, feedback=feedback,
                                        is_child_algorithm=True)
                if feedback.isCanceled():
                    raise QgsProcessingException('Cancelled')
                return result['OUTPUT']

            utm = QgsCoordinateReferenceSystem('EPSG:32638')
            polygons = run('native:reprojectlayer', INPUT=parameters['POLYGONS'], TARGET_CRS=utm, OUTPUT='memory:')
            lines = run('native:reprojectlayer', INPUT=parameters['LINES'], TARGET_CRS=utm, OUTPUT='memory:')
            summed = run('native:sumlinelengths', POLYGONS=polygons, LINES=lines,
                         LEN_FIELD='length_m', COUNT_FIELD='lines', OUTPUT='memory:')
            with_km = run('native:fieldcalculator', INPUT=summed, FIELD_NAME='length_km', FIELD_TYPE=0,
                          FIELD_LENGTH=12, FIELD_PRECISION=2, FORMULA='"length_m" / 1000', OUTPUT='memory:')
            result = run('native:fieldcalculator', INPUT=with_km, FIELD_NAME='km_per_km2', FIELD_TYPE=0,
                         FIELD_LENGTH=12, FIELD_PRECISION=3,
                         FORMULA='"length_km" / (area($geometry) / 1000000)', OUTPUT=parameters['OUTPUT'])
            return {'OUTPUT': result}
    ```

??? success "ამოხსნა 2.2"
    ```python
    import os
    os.makedirs(base + '/part_2', exist_ok=True)
    gpkg = base + '/data/topic06.gpkg'

    for name in ('roads', 'rivers'):
        out = f'{base}/part_2/density_{name}.gpkg'
        processing.run('script:line_density', {
            'POLYGONS': gpkg + '|layername=regions',
            'LINES': f'{gpkg}|layername={name}',
            'OUTPUT': out})
        layer = QgsVectorLayer(out, name, 'ogr')
        top = max(layer.getFeatures(), key=lambda f: f['km_per_km2'])
        print(name, top['name'], top['km_per_km2'])
    ```
    > ორივე გზით სიგრძე UTM 38N-ში იზომება, ამიტომ რიცხვები პრაქტიკულად უნდა ემთხვეოდეს. მცირე განსხვავება შესაძლებელია, რადგან `native:sumlinelengths` სიგრძეს ელიფსოიდზე ზომავს, `geometry().length()` კი რუკის სიბრტყეზე.
