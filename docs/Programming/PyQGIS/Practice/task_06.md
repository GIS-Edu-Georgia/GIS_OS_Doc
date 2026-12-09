# 📝 დავალება 6

**საჭირო თემები:** [DEM-ის დამუშავება](../PyQGIS_topics/PyQGIS_Raster_DEM.md), [რასტრის სტატისტიკა](../PyQGIS_topics/PyQGIS_Raster_Statistics.md)

**მონაცემები:** SRTM ფილა `N42E042.hgt` (SRTMGL1, 1 რკ. წამი ≈ 30 მ, EPSG:4326).

**ჩამოსატვირთი ფაილები:**

- [`SRTM_N42E042_N42E043.7z`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/srtm-data-v1/SRTM_N42E042_N42E043.7z): SRTM ფილები (18 MB, ამოარქივების შემდეგ 52 MB; საჭიროა [7-Zip](https://www.7-zip.org/)). ამ დავალებისთვის გჭირდებათ მხოლოდ `N42E042.hgt`.

**დავალებაში გამოყენებული წერტილი** (EPSG:32638, WGS 84 / UTM ზონა 38N): `X = 333174.31`, `Y = 4667368.31`.

---

## ნაწილი 1 (საქაღალდე: `part_1`)

1. `N42E042` რასტრული ფილიდან ამოიღეთ მინიმალური და მაქსიმალური მნიშვნელობა და შეინახეთ დალაგებულად `txt` ფაილში (`stats.txt`).
2. შეუცვალეთ რასტრს საკოორდინატო სისტემა შესაბამის UTM ზონაზე (EPSG:32638, 30 მ უჯრა, bilinear). შეინახეთ `N42E042_utm.tif`.
3. ამოიღეთ პიქსელის მნიშვნელობა წერტილზე `X = 333174.31`, `Y = 4667368.31` და დაბეჭდეთ კონსოლში.

> წერტილი UTM-შია მოცემული, ამიტომ პიქსელის მნიშვნელობა გადაყვანილი რასტრიდან იკითხება. ორიგინალი რასტრი გრადუსებშია და იმავე წერტილის წინასწარ გარდაქმნა დაგჭირდებოდათ.

??? success "ამოხსნა 1.1"
    ```python
    dem = base + '/Raster/N42E042.hgt'
    rl = QgsRasterLayer(dem, 'N42E042')

    stats = rl.dataProvider().bandStatistics(1, QgsRasterBandStats.All)
    print(f"Min: {stats.minimumValue}, Max: {stats.maximumValue}")   # ესენი თვისებებია, ფრჩხილების გარეშე

    with open(base + '/part_1/stats.txt', 'w', encoding='utf-8') as f:
        f.write('Layer:   N42E042\n')
        f.write(f'Minimum: {stats.minimumValue}\n')
        f.write(f'Maximum: {stats.maximumValue}\n')
    ```

??? success "ამოხსნა 1.2"
    ```python
    utm = base + '/Raster/N42E042_utm.tif'

    processing.run('gdal:warpreproject', {
        'INPUT': rl,
        'SOURCE_CRS': None,
        'TARGET_CRS': QgsCoordinateReferenceSystem('EPSG:32638'),
        'RESAMPLING': 1,           # ბილინეარული
        'NODATA': None, 'TARGET_RESOLUTION': 30,
        'OPTIONS': 'COMPRESS=DEFLATE', 'DATA_TYPE': 0,
        'TARGET_EXTENT': None, 'TARGET_EXTENT_CRS': None,
        'MULTITHREADING': False, 'EXTRA': '',
        'OUTPUT': utm})
    ```

??? success "ამოხსნა 1.3"
    ```python
    layer = QgsRasterLayer(utm, 'N42E042_utm')
    point = QgsPointXY(333174.31, 4667368.31)      # მძიმე აუცილებელია

    value, ok = layer.dataProvider().sample(point, 1)
    print('Pixel value:', value, '| რასტრის შიგნითაა:', ok)
    ```

---

## ნაწილი 2 (საქაღალდე: `part_2`)

1. `N42E042` ფილაზე გამოთვალეთ მოცულობა (`native:rastersurfacevolume`).
2. ფილა მოჭერით Extent-ის მიხედვით (`gdal:cliprasterbyextent`).
3. წერტილიდან `X = 333174.31`, `Y = 4667368.31` ამოჭერით კვადრატი: 30 მ ოთხივე მხარეს (60 × 60 მ კვადრატი).
4. მიეცით რელიეფს ფერთა პალიტრა.

> იმუშავეთ UTM რასტრით `N42E042_utm.tif`: მოცულობა კუბურ მეტრებში მხოლოდ მეტრულ საკოორდინატო სისტემაში გამოითვლება.

??? success "ამოხსნა 2.1"
    ```python
    layer = QgsRasterLayer(utm, 'N42E042_utm')

    res = processing.run('native:rastersurfacevolume', {
        'INPUT': layer, 'BAND': 1,
        'LEVEL': 0,                # საბაზო დონე, იხილეთ შენიშვნა
        'METHOD': 0,               # 0: მხოლოდ დონის ზემოთ მდებარე ნაწილი
        'OUTPUT_HTML_FILE': base + '/part_2/volume.html',
        'OUTPUT_TABLE': base + '/part_2/volume.csv'})
    print('მოცულობა (მ³):', res['VOLUME'])
    print('ფართობი (მ²):', res['AREA'], '| პიქსელები:', res['PIXEL_COUNT'])
    ```
    > **საბაზო დონე (`LEVEL`).** მოცულობა არის (უჯრის სიმაღლე − `LEVEL`) × უჯრის ფართობის ჯამი.
    >
    > - `LEVEL = 0`: მოცულობა სიმაღლის სისტემის ნულის (ზღვის დონის) ზემოთ. გამოიყენეთ, როცა კითხვაა „რამდენი მასაა ზღვის დონიდან ზემოთ" ან როცა ტერიტორიებს ადარებთ.
    > - `LEVEL =` ფილის მინიმუმი (`stats.minimumValue`): რელიეფის ფორმის მოცულობა მისივე ყველაზე დაბალი წერტილის ზემოთ. გამოიყენეთ, როცა თვითონ ფორმას იკვლევთ.
    >
    > ორი შედეგი (მინიმუმი × ფართობი)-ით განსხვავდება. თქვენ გადაწყვიტეთ, რომელი პასუხობს თქვენს კითხვას, და მიუთითეთ ანგარიშში.
    >
    > **სიმაღლის სისტემა.** SRTM-ის სიმაღლეები EGM96 გეოიდს ეყრდნობა. საქართველოში ოფიციალურად *ბალტიის 1977* სიმაღლის სისტემა გამოიყენება (`EPSG:5705`). ამ ორს შორის ზუსტი გარდაქმნა აქ არ გამოიყენება, ამიტომ `LEVEL = 0` SRTM-ის ნულია და ზუსტად ბალტიის 1977-ის ნულს არ ემთხვევა. `EPSG:5705` (სიმაღლის სისტემა) არ აგერიოთ `EPSG:5105`-ში, რომელიც ნორვეგიის ჰორიზონტალური პროექციაა.

??? success "ამოხსნა 2.2"
    ```python
    e = layer.extent()
    w, h = e.width(), e.height()
    # ფილის ცენტრალური მესამედი
    ext = f"{e.xMinimum() + w/3},{e.xMaximum() - w/3},{e.yMinimum() + h/3},{e.yMaximum() - h/3} [EPSG:32638]"

    processing.run('gdal:cliprasterbyextent', {
        'INPUT': layer, 'PROJWIN': ext,
        'OVERCRS': False, 'NODATA': None,
        'OPTIONS': 'COMPRESS=DEFLATE', 'DATA_TYPE': 0, 'EXTRA': '',
        'OUTPUT': base + '/part_2/dem_extent_clip.tif'})
    ```

??? success "ამოხსნა 2.3"
    ```python
    p = QgsPointXY(333174.31, 4667368.31)
    d = 30                                          # მეტრი ყოველი მიმართულებით
    ext = f"{p.x() - d},{p.x() + d},{p.y() - d},{p.y() + d} [EPSG:32638]"

    processing.run('gdal:cliprasterbyextent', {
        'INPUT': layer, 'PROJWIN': ext,
        'OVERCRS': False, 'NODATA': None,
        'OPTIONS': '', 'DATA_TYPE': 0, 'EXTRA': '',
        'OUTPUT': base + '/part_2/dem_square.tif'})
    ```
    > 30 მ უჯრის შემთხვევაში შედეგი 2 × 2 პიქსელია. GDAL ჭრას უჯრების ბადეზე ასწორებს.

??? success "ამოხსნა 2.4"
    ```python
    from qgis.PyQt.QtGui import QColor

    shader = QgsRasterShader()
    ramp = QgsColorRampShader()
    ramp.setColorRampType(QgsColorRampShader.Interpolated)
    ramp.setColorRampItemList([
        QgsColorRampShader.ColorRampItem(0,    QColor(0, 0, 255),     'Low'),
        QgsColorRampShader.ColorRampItem(1000, QColor(255, 255, 0),   'Mid'),
        QgsColorRampShader.ColorRampItem(2000, QColor(255, 0, 0),     'High'),
        QgsColorRampShader.ColorRampItem(4000, QColor(255, 255, 255), 'Peak')])
    shader.setRasterShaderFunction(ramp)

    layer.setRenderer(QgsSingleBandPseudoColorRenderer(layer.dataProvider(), 1, shader))
    layer.triggerRepaint()
    ```
    > ფილის მაქსიმუმი 3992 მ-ია, ამიტომ პალიტრა 4000 მ-მდე გავაგრძელეთ. ბოლო ფერის გარეშე 2000 მ-ზე მაღლა ყველაფერი ერთი ფერით შეიღებებოდა.
