# 📝 PyQGIS — პრაქტიკული დავალებები

ამ განყოფილებაში თავმოყრილია სტუდენტებისთვის განკუთვნილი პრაქტიკული დავალებები. ყველა ოპერაცია უნდა შესრულდეს **PyQGIS-ით** (QGIS-ის Python კონსოლში).

| # | დავალება | თემები |
|---|----------|--------|
| 1 | [დავალება 1](task_01.md) | შრის შექმნა, ველების წაშლა, XY, ფართობი/პერიმეტრი (UTM), დუბლიკატები |
| 2 | [დავალება 2](task_02.md) | ატრიბუტული და სივრცითი მონიშვნა, წაშლა, მოჭრა, DMS → ათწილადი, სიგრძეები (ელიფსოიდი/UTM) |
| 3 | [დავალება 3](task_03.md) | ატრიბუტული მონიშვნა და ექსპორტი, შრეების გაერთიანება, წაშლა, lat/long და X/Y (UTM), ექსპორტი ცხრილში |
| 4 | [დავალება 4](task_04.md) | რასტრების გაერთიანება, მოჭრა საზღვრით, UTM-ში გადაყვანა, დახრილობა, ექსპოზიცია, რელიეფის ჩრდილი |
| 5 | [დავალება 5](task_05.md) | იზოჰიფსები, ჰისტოგრამა, ჩარჩოდან პოლიგონი, TIN ინტერპოლაცია |
| 6 | [დავალება 6](task_06.md) | მინ/მაქს ტექსტურ ფაილში, პიქსელის მნიშვნელობა, UTM, მოცულობა, მოჭრა, ფერთა პალიტრა |

---

## 📋 ზოგადი წესები

- საქაღალდეს დაარქვით თქვენი სახელი და გვარი, მაგ. `Giorgi_Kapanadze_task1`.
- არქივების, საქაღალდეების, ფაილების, ცხრილის სვეტების, ცვლადების, ფუნქციებისა და კლასების სახელებში გამოიყენეთ **მხოლოდ ლათინური ასოები და ქვედა ტირე**. ქართული ასოები და სხვა სიმბოლოები აკრძალულია.
- შრეების, სვეტებისა და გამოსავალი საქაღალდეების სახელები (სადაც პირობაში არ არის მითითებული) თავად აირჩიეთ GIS-ის ფაილური ორგანიზების პრინციპებით.
- სკრინშოტი გადაიღეთ მთლიანი ეკრანის (Snipping Tool). კლასში ატვირთეთ **მხოლოდ სკრინშოტები**.
- უნივერსიტეტის კომპიუტერებზე იმუშავეთ `C:\Users\Public\` ან `C:\Users\Public\Documents` საქაღალდეში.
- ყველა ოპერაცია დაწერეთ PyQGIS-ით და კოდის სკრინშოტები შეინახეთ `screenshot` საქაღალდეში.

---

## 📦 მონაცემები

დავალებების მონაცემები განთავსდება საქაღალდეში
[`sample_data/practice`](https://github.com/ezdanapak/GIS_OS_Doc/tree/main/docs/Programming/PyQGIS/sample_data/practice).
თითოეული დავალების გვერდზე მითითებულია საჭირო ფაილები.

SRTM რელიეფის ფილები მე-4 და მე-5 დავალებისთვის ცალკე, GitHub Release-იდან ჩამოიტვირთება: [`SRTM_N42E042_N42E043.7z`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/srtm-data-v1/SRTM_N42E042_N42E043.7z) (18 MB, საჭიროა 7-Zip).

OpenStreetMap-ის შრეები (საქართველო, 8 shapefile) ერთ არქივადაა: [`OSM_shp_PyQGIS.zip`](https://github.com/GIS-Edu-Georgia/GIS_OS_Doc/releases/download/osm-data-v1/OSM_shp_PyQGIS.zip) (8 MB; მათ შორის `gis_osm_roads_free_Batumi`). მონაცემები © OpenStreetMap contributors (ODbL).

---

## 💡 ამოხსნები { #solutions }

ყოველი ამოცანის ქვეშ არის დაკეცილი ბლოკი **„ამოხსნა"**. ჯერ სცადეთ დამოუკიდებლად და ბლოკი გახსენით მხოლოდ შემდეგ.
ამოხსნებში ბილიკები და სვეტების სახელები ილუსტრაციისთვისაა; მოარგეთ თქვენს მონაცემებს.

??? tip "ზოგადი დამხმარე კოდი (გამოიყენება ყველა დავალებაში)"
    ```python
    from qgis.core import *
    import processing

    base = r'C:/Users/Public/Documents/practice'   # თქვენი სამუშაო საქაღალდე

    def save_shp(layer, path):
        """ინახავს შრეს Shapefile-ად (UTF-8)."""
        opts = QgsVectorFileWriter.SaveVectorOptions()
        opts.driverName = 'ESRI Shapefile'
        opts.fileEncoding = 'UTF-8'
        res = QgsVectorFileWriter.writeAsVectorFormatV3(
            layer, path, QgsProject.instance().transformContext(), opts)
        return res[0] == QgsVectorFileWriter.NoError
    ```
