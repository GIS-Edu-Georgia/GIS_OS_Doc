# 📝 დავალება 4

**საჭირო თემები:** [DEM-ის დამუშავება](../PyQGIS_topics/PyQGIS_Raster_DEM.md), [ვექტორული დამუშავება](../PyQGIS_topics/PyQGIS_Vector_Processing.md)

**მონაცემები:** SRTM ფილები `N42E042.hgt`, `N42E043.hgt` (SRTMGL1, 1 რკ. წამი ≈ 30 მ, EPSG:4326) და OpenStreetMap-ის შრე `gis_osm_adminareas_a_free_1.shp` (EPSG:4326).

**ჩამოსატვირთი ფაილები:**

- [`SRTM_N42E042_N42E043.7z`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/srtm-data-v1/SRTM_N42E042_N42E043.7z): SRTM ფილები `N42E042.hgt`, `N42E043.hgt` (18 MB, ამოარქივების შემდეგ 52 MB; საჭიროა [7-Zip](https://www.7-zip.org/)).
- [`OSM_shp_PyQGIS.zip`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/osm-data-v1/OSM_shp_PyQGIS.zip): OpenStreetMap-ის შრეები (8 MB); ამ დავალებისთვის გჭირდებათ `gis_osm_adminareas_a_free_1.shp` საქაღალდიდან `OSM_shp_light_pyQGIS`.

---

## ნაწილი 1 (საქაღალდე: `part_1`)

1. გააერთიანეთ რასტრული ფილები `N42E042` და `N42E043`. შეინახეთ `dem_merged.tif`.
2. `gis_osm_adminareas_a_free_1` შრის ყველა ობიექტი გააერთიანეთ ერთ ობიექტად, რომ მიიღოთ ერთიანი საზღვარი. შეინახეთ `adminareas_dissolved`.
3. მოჭერით გაერთიანებული რასტრი (`dem_merged`) გაერთიანებული საზღვრით (`adminareas_dissolved`). შეინახეთ `dem_clip.tif`.

??? success "ამოხსნა 1.1"
    ```python
    tile1 = base + '/Raster/N42E042.hgt'
    tile2 = base + '/Raster/N42E043.hgt'

    processing.run('gdal:merge', {
        'INPUT': [tile1, tile2],
        'PCT': False, 'SEPARATE': False,
        'NODATA_INPUT': None, 'NODATA_OUTPUT': None,
        'OPTIONS': '', 'EXTRA': '',
        'DATA_TYPE': 1,            # Int16 (SRTM-ის ტიპი)
        'OUTPUT': base + '/Raster/dem_merged.tif'})
    ```

??? success "ამოხსნა 1.2"
    ```python
    processing.run('native:dissolve', {
        'INPUT': base + '/shp/gis_osm_adminareas_a_free_1.shp',
        'FIELD': [],               # ცარიელი სია: ყველა ობიექტი ერთად
        'OUTPUT': base + '/shp/adminareas_dissolved.shp'})
    ```

??? success "ამოხსნა 1.3"
    ```python
    processing.run('gdal:cliprasterbymasklayer', {
        'INPUT': base + '/Raster/dem_merged.tif',
        'MASK': base + '/shp/adminareas_dissolved.shp',
        'SOURCE_CRS': None, 'TARGET_CRS': None, 'TARGET_EXTENT': None,
        'NODATA': -32768,
        'ALPHA_BAND': False,
        'CROP_TO_CUTLINE': False,  # იხილეთ შენიშვნა
        'KEEP_RESOLUTION': True, 'SET_RESOLUTION': False,
        'MULTITHREADING': False,
        'OPTIONS': 'COMPRESS=DEFLATE', 'DATA_TYPE': 0, 'EXTRA': '',
        'OUTPUT': base + '/Raster/dem_clip.tif'})
    ```
    > საზღვარი მთელ საქართველოს ფარავს და ორი ფილის ფარგლებს ბევრად სცდება. თუ `CROP_TO_CUTLINE` ჩართულია, შედეგი საზღვრის მთელ გაბარიტზე გაიწელება და ძალიან დიდი გამოვა. გამორთვისას რასტრი თავის გაბარიტს ინარჩუნებს და საზღვარს გარეთ უჯრედები `NODATA` ხდება. ორივე შრე EPSG:4326-შია, ამიტომ გადაპროექცია საჭირო არ არის.

---

## ნაწილი 2 (საქაღალდე: `part_2`)

რასტრზე **`N42E042`** (ერთ ფილაზე, არა გაერთიანებულზე):

1. გადაიყვანეთ რასტრი EPSG:32638-ში (UTM 38N), უჯრედის ზომა 30 მ, ინტერპოლაცია *bilinear*. შეინახეთ `N42E042_utm.tif`. (მიზეზი: რასტრი გრადუსებშია, სიმაღლე კი მეტრებში, ამიტომ დახრილობა გეოგრაფიულ CRS-ში არასწორად გამოითვლება.)
2. გადაყვანილ რასტრზე (`N42E042_utm`) ააგეთ ფერდობების დახრილობა (*slope*). შეინახეთ `N42E042_slope.tif`.
3. ააგეთ ექსპოზიცია (*aspect*). შეინახეთ `N42E042_aspect.tif`.
4. ააგეთ რელიეფის ჩრდილი (*hillshade*). შეინახეთ `N42E042_hillshade.tif`.

??? success "ამოხსნა 2.1 – 2.4"
    ```python
    # 1. გადაყვანა UTM-ში: რასტრი გრადუსებშია (EPSG:4326), სიმაღლე კი მეტრებში,
    # ამიტომ UTM-ის გარეშე დახრილობა თითქმის ყველგან 90° გამოვა.
    processing.run('gdal:warpreproject', {
        'INPUT': base + '/Raster/N42E042.hgt',
        'SOURCE_CRS': QgsCoordinateReferenceSystem('EPSG:4326'),
        'TARGET_CRS': QgsCoordinateReferenceSystem('EPSG:32638'),
        'RESAMPLING': 1,           # bilinear
        'NODATA': None, 'TARGET_RESOLUTION': 30,
        'OPTIONS': 'COMPRESS=DEFLATE', 'DATA_TYPE': 0,
        'TARGET_EXTENT': None, 'TARGET_EXTENT_CRS': None,
        'MULTITHREADING': False, 'EXTRA': '',
        'OUTPUT': base + '/Raster/N42E042_utm.tif'})
    dem = base + '/Raster/N42E042_utm.tif'

    # 2. დახრილობა
    processing.run('native:slope', {
        'INPUT': dem, 'Z_FACTOR': 1,
        'OUTPUT': base + '/Raster/N42E042_slope.tif'})

    # 3. ექსპოზიცია
    processing.run('native:aspect', {
        'INPUT': dem, 'Z_FACTOR': 1,
        'OUTPUT': base + '/Raster/N42E042_aspect.tif'})

    # 4. რელიეფის ჩრდილი
    processing.run('native:hillshade', {
        'INPUT': dem, 'Z_FACTOR': 1, 'AZIMUTH': 300, 'V_ANGLE': 40,
        'OUTPUT': base + '/Raster/N42E042_hillshade.tif'})
    ```
    > გეოგრაფიულ CRS-ში (გრადუსი) მდებარე DEM-ზე ეს ალგორითმები უჯრედის ზომას გრადუსებად იღებს, სიმაღლეს კი მეტრებად და დახრილობა თითქმის ყველგან 90° გამოდის (გამოცდაზე: საშუალო ≈ 89°, მაშინ როცა UTM-ში გადაყვანის შემდეგ ≈ 17°). `Z_FACTOR = 1` მხოლოდ მეტრულ CRS-შია სწორი.
