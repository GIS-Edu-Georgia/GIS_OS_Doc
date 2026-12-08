# 📝 დავალება 5

**საჭირო თემები:** [DEM-ის დამუშავება](../PyQGIS_topics/PyQGIS_Raster_DEM.md), [რასტრის სტატისტიკა](../PyQGIS_topics/PyQGIS_Raster_Statistics.md)

**მონაცემები:** SRTM ფილა `N42E042.hgt` (SRTMGL1, 1 რკ. წამი ≈ 30 მ, EPSG:4326).

**ჩამოსატვირთი ფაილები:**

- [`SRTM_N42E042_N42E043.7z`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/srtm-data-v1/SRTM_N42E042_N42E043.7z): SRTM ფილები (18 MB, ამოარქივების შემდეგ 52 MB; საჭიროა [7-Zip](https://www.7-zip.org/)). ამ დავალებისთვის გჭირდებათ მხოლოდ `N42E042.hgt`.

---

## ნაწილი 1 (საქაღალდე: `part_1`)

1. `N42E042` რასტრული ფილიდან ააგეთ იზოჰიფსები 100 მეტრიანი ინტერვალით. შეინახეთ `contours_100.shp`.
2. ააგეთ ამავე რასტრზე ჰისტოგრამა 15 BINS-ით.
3. ამავე რასტრის ჩარჩოდან ააგეთ გეომეტრიით პოლიგონალური შრე. შეინახეთ `N42E042_extent.shp`.

??? success "ამოხსნა 1.1"
    ```python
    dem = base + '/Raster/N42E042.hgt'

    processing.run('gdal:contour', {
        'INPUT': dem, 'BAND': 1,
        'INTERVAL': 100,           # იზოჰიფსების ინტერვალი მეტრებში
        'FIELD_NAME': 'ELEV',      # ველი, რომელშიც სიმაღლე ინახება
        'CREATE_3D': False, 'IGNORE_NODATA': False,
        'NODATA': None, 'OFFSET': 0, 'EXTRA': '',
        'OUTPUT': base + '/shp/contours_100.shp'})
    ```

??? success "ამოხსნა 1.2"
    ```python
    import matplotlib.pyplot as plt

    rl = QgsRasterLayer(dem, 'N42E042')
    st = rl.dataProvider().bandStatistics(1, QgsRasterBandStats.All)
    bins = 15
    h = rl.dataProvider().histogram(1, bins, st.minimumValue, st.maximumValue)

    step = (st.maximumValue - st.minimumValue) / bins
    xs = [st.minimumValue + i * step for i in range(bins)]
    plt.bar(xs, h.histogramVector, width=step, align='edge')
    plt.xlabel('სიმაღლე (მ)'); plt.ylabel('პიქსელები')
    plt.savefig(base + '/Raster/histogram_15.png')
    plt.show()
    ```

??? success "ამოხსნა 1.3"
    ```python
    processing.run('native:polygonfromlayerextent', {
        'INPUT': dem,
        'ROUND_TO': 0,             # 0: ზუსტი ჩარჩო, დამრგვალების გარეშე
        'OUTPUT': base + '/shp/N42E042_extent.shp'})
    ```

---

## ნაწილი 2 (საქაღალდე: `part_2`)

1. `N42E042` რასტრული ფილიდან ააგეთ იზოჰიფსები 100 მეტრიანი ინტერვალით.
2. ამავე იზოჰიფსებიდან მოახდინეთ TIN მოდელის ინტერპოლაცია (რასტრი ცალკე, ვექტორული შრე ცალკე).
3. ააგეთ ამავე რასტრზე ჰისტოგრამა 15 BINS-ით.

??? success "ამოხსნა 2.1"
    იგივე კოდი, რაც ამოხსნა 1.1-ში, შედეგი შეინახეთ `part_2` საქაღალდეში.

??? success "ამოხსნა 2.2"
    ```python
    # 1) გაამარტივეთ იზოჰიფსები. მთლიანი ფილის 100 მ იზოჰიფსებს
    #    დაახლოებით 1,5 მლნ წვერო აქვს; TIN ალგორითმისთვის ეს ძალიან ბევრია.
    processing.run('native:simplifygeometries', {
        'INPUT': base + '/shp/contours_100.shp',
        'METHOD': 0,               # მანძილი (Douglas-Peucker)
        'TOLERANCE': 0.002,        # გრადუსი, დაახლოებით 200 მ
        'OUTPUT': base + '/shp/contours_100_simpl.shp'})

    # 2) TIN ინტერპოლაცია
    lyr = QgsVectorLayer(base + '/shp/contours_100_simpl.shp', 'c', 'ogr')
    idx = lyr.fields().indexOf('ELEV')
    ext = QgsRasterLayer(dem, 'N42E042').extent()

    processing.run('qgis:tininterpolation', {
        # layer :: ~ :: 0 (ობიექტები) :: ~ :: ველის ინდექსი :: ~ :: 1 (მნიშვნელობა)
        'INTERPOLATION_DATA': f"{lyr.source()}::~::0::~::{idx}::~::1",
        'METHOD': 0,               # 0: წრფივი, 1: Clough-Toucher
        'EXTENT': f"{ext.xMinimum()},{ext.xMaximum()},{ext.yMinimum()},{ext.yMaximum()} [EPSG:4326]",
        'PIXEL_SIZE': 0.003,       # გრადუსი, დაახლოებით 300 მ
        'OUTPUT': base + '/Raster/tin_interp.tif',            # რასტრი
        'TRIANGULATION': base + '/shp/tin_triangulation.shp'  # ვექტორი (სამკუთხედების გვერდები)
    })
    ```
    > ნუ მოახდენთ სრული სიზუსტის იზოჰიფსების ინტერპოლაციას წვრილი პიქსელით: პროცესი ძალიან დიდხანს გრძელდება, ტრიანგულაციის ფაილი ასობით მეგაბაიტამდე იზრდება და QGIS-მა შეიძლება გაჩერდეს. ხაზების გამარტივებით და უფრო მსხვილი პიქსელით გაშვება რამდენიმე წამში სრულდება. `tin_triangulation.shp` დაახლოებით 50 MB-ია.

??? success "ამოხსნა 2.3"
    იგივე კოდი, რაც ამოხსნა 1.2-ში, შედეგი შეინახეთ `part_2` საქაღალდეში.
