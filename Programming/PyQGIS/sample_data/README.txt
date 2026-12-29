PyQGIS - სასწავლო მონაცემები (sample_data)
===========================================

ამ საქაღალდეში ინახება ფაილები, რომლებსაც დოკუმენტაციის PyQGIS მაგალითები კითხულობს.
ყოველი თემისთვის ცალკე ქვესაქაღალდეა.

სტრუქტურა:

  sample_data/
  |-- README.txt
  |-- topic_03/                           გვერდი: PyQGIS_SQL_Spatial_Selection.md
  |   `-- topic03_osm.zip                 GeoPackage: admin, places, pois, roads, buildings
  |                                       (© OpenStreetMap contributors, ODbL; ამწყობი: scripts/make_topic03_data.py)
  `-- temperatures/                       გვერდი: PyQGIS_temperatures.md
      |-- temperatures.csv                station, temp_c, date
      `-- exported_temperatures.csv       X, Y, station, temp_c, date (WGS 84, EPSG:4326)

წესები ახალი ფაილის დამატებისას:

  1. ქვესაქაღალდის სახელი იყოს შესაბამისი გვერდის თემა (მცირე ასოებით, ლათინურად).
  2. ფაილი იყოს UTF-8 კოდირებით და მცირე ზომის (სასურველია 1 MB-მდე; topic_03 გამონაკლისია, 3 MB).
  3. დაამატე ფაილის აღწერა ამ README-ში და ბმული შესაბამის დოკუმენტაციის გვერდზე.
  4. არ ატვირთო პირადი ან მგრძნობიარე მონაცემები.

topic_06/topic06_data.zip — მე-6 თემა (ბუფერი, Dissolve, ამოჭრა): topic06.gpkg (OSM, ODbL) და
geostat_population_2024.csv (საქსტატი, 2024 წლის აღწერა). აგება: scripts/make_topic06_data.py

topic_07/topic07_data.zip — მე-7 თემა (ობიექტების გაერთიანება): topic07.gpkg (OSM, ODbL) და
საქსტატის 2024 წლის მოსახლეობის ცხრილები. აგება: scripts/make_topic07_data.py

topic_09/topic09_data.zip — მე-9 თემა (DEM, დახრილობა, ექსპოზიცია): NASA SRTM 1" (public domain),
OSM საზღვრები (ODbL) და საქსტატის 2024 წლის მოსახლეობა. აგება: scripts/make_topic09_data.py
ამავე ფაილს იყენებს მე-11 თემაც (რასტრის სტატისტიკა).
