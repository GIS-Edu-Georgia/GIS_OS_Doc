/* SQL / PostGIS ქვიზი. წყარო: https://gis-edu-georgia.github.io/sql-postgis-course/
   კითხვა: [ka, en, [პასუხები "ka|en"], სწორის ინდექსი, განმარტება {ka, en}] */
(window.QUIZ_SUBJECTS = window.QUIZ_SUBJECTS || []).push({
 "id": "sql-postgis",
 "icon": "🐘",
 "title": {
  "ka": "SQL და PostGIS",
  "en": "SQL and PostGIS"
 },
 "desc": {
  "ka": "14 თავი: SQL, სივრცული ფუნქციები, ინდექსები, ადმინისტრირება",
  "en": "14 chapters: SQL, spatial functions, indexes, administration"
 },
 "quizzes": [
  {
   "id": "ch1",
   "title": {
    "ka": "1. ბაზები და გარემო",
    "en": "1. Databases and environment"
   },
   "questions": [
    [
     "რა არის DBMS?",
     "What is a DBMS?",
     [
      "ბაზის მმართველი პროგრამა|Software that manages a database",
      "მონაცემების ერთი ცხრილი|A single data table",
      "რუკის ფორმატი|A map format"
     ],
     0,
     {
      "ka": "ბაზა მონაცემებია, DBMS კი მათი მმართველი.",
      "en": "The database is the data; the DBMS manages it."
     }
    ],
    [
     "რა არის PostGIS?",
     "What is PostGIS?",
     [
      "ცალკე ბაზის სერვერი|A separate database server",
      "PostgreSQL-ის სივრცული გაფართოება|A spatial extension of PostgreSQL",
      "QGIS-ის მოდული|A QGIS plugin"
     ],
     1,
     {
      "ka": "გაფართოება თითო ბაზაში ირთვება.",
      "en": "The extension is enabled per database."
     }
    ],
    [
     "რომელი ბრძანება რთავს PostGIS-ს ბაზაში?",
     "Which command enables PostGIS in a database?",
     [
      "`INSTALL postgis;`",
      "`ENABLE postgis;`",
      "`CREATE EXTENSION postgis;`"
     ],
     2,
     {
      "ka": "ჯერ `CREATE DATABASE`, მერე `\\c` და გაფართოება.",
      "en": "`CREATE DATABASE`, then `\\c`, then the extension."
     }
    ]
   ]
  },
  {
   "id": "ch2",
   "title": {
    "ka": "2. მონაცემების ჩატვირთვა",
    "en": "2. Loading data"
   },
   "questions": [
    [
     "რომელი ხელსაწყო ტვირთავს GeoPackage-ს PostGIS-ში?",
     "Which tool loads a GeoPackage into PostGIS?",
     [
      "`ogr2ogr`",
      "`pg_dump`",
      "`psql -c`"
     ],
     0,
     {
      "ka": "`ogr2ogr -f PostgreSQL \"PG:…\" file.gpkg`.",
      "en": "`ogr2ogr -f PostgreSQL \"PG:…\" file.gpkg`."
     }
    ],
    [
     "SRID 4326-ის ერთეულია:",
     "The unit of SRID 4326 is:",
     [
      "მეტრი|metres",
      "გრადუსი|degrees",
      "კილომეტრი|kilometres"
     ],
     1,
     {
      "ka": "4326 = WGS 84.",
      "en": "4326 is WGS 84."
     }
    ],
    [
     "ჩატვირთვის შემდეგ რას ამოწმებთ?",
     "What do you check after loading?",
     [
      "მხოლოდ ფაილის სახელს|Only the file name",
      "პაროლის სიგრძეს|The password length",
      "რაოდენობას, ტიპსა და SRID-ს|Count, type and SRID"
     ],
     2,
     {
      "ka": "`count(*)` და `geometry_columns`.",
      "en": "`count(*)` and `geometry_columns`."
     }
    ]
   ]
  },
  {
   "id": "ch3",
   "title": {
    "ka": "3. SQL-ის საფუძვლები",
    "en": "3. SQL basics"
   },
   "questions": [
    [
     "როგორ ვპოულობთ ცარიელ (NULL) სახელებს?",
     "How do we find NULL names?",
     [
      "`WHERE name IS NULL`",
      "`WHERE name = NULL`",
      "`WHERE name = ''`"
     ],
     0,
     {
      "ka": "`= NULL` არასდროს არის ჭეშმარიტი.",
      "en": "`= NULL` is never true."
     }
    ],
    [
     "`count(name)` რას ითვლის?",
     "What does `count(name)` count?",
     [
      "ყველა სტრიქონს|All rows",
      "სტრიქონებს, სადაც name არ არის NULL|Rows where name is not NULL",
      "მხოლოდ უნიკალურ სახელებს|Only distinct names"
     ],
     1,
     {
      "ka": "ყველა სტრიქონს `count(*)` ითვლის.",
      "en": "`count(*)` counts all rows."
     }
    ],
    [
     "რა ფილტრავს ჯგუფებს?",
     "What filters groups?",
     [
      "`WHERE`",
      "`ORDER BY`",
      "`HAVING`"
     ],
     2,
     {
      "ka": "`WHERE` სტრიქონებს ფილტრავს.",
      "en": "`WHERE` filters rows."
     }
    ],
    [
     "`LEFT JOIN`:",
     "A `LEFT JOIN`:",
     [
      "მარცხენა ცხრილს სრულად ინარჩუნებს|keeps every row of the left table",
      "მხოლოდ დამთხვეულებს ტოვებს|keeps only matches",
      "ცხრილებს შლის|deletes tables"
     ],
     0,
     {
      "ka": "დაუმთხვეველზე მარჯვენა სვეტები NULL-ია.",
      "en": "Unmatched rows get NULL on the right."
     }
    ],
    [
     "ცვლილების გასაუქმებლად ტრანზაქციაში:",
     "To undo a change inside a transaction:",
     [
      "`COMMIT`",
      "`ROLLBACK`",
      "`DROP`"
     ],
     1,
     {
      "ka": "`BEGIN` → ცვლილება → `COMMIT` ან `ROLLBACK`.",
      "en": "`BEGIN`, change, then `COMMIT` or `ROLLBACK`."
     }
    ]
   ]
  },
  {
   "id": "ch4",
   "title": {
    "ka": "4. გეომეტრია",
    "en": "4. Geometry"
   },
   "questions": [
    [
     "`ST_MakePoint(x, y)`-ში x არის:",
     "In `ST_MakePoint(x, y)`, x is:",
     [
      "განედი|latitude",
      "სიმაღლე|height",
      "გრძედი|longitude"
     ],
     2,
     {
      "ka": "x = გრძედი, y = განედი.",
      "en": "x is longitude, y is latitude."
     }
    ],
    [
     "რა ამოწმებს გეომეტრიის სისწორეს?",
     "What checks whether a geometry is valid?",
     [
      "`ST_IsValid`",
      "`ST_IsEmpty`",
      "`ST_SRID`"
     ],
     0,
     {
      "ka": "მიზეზს `ST_IsValidReason` აჩვენებს.",
      "en": "`ST_IsValidReason` shows why."
     }
    ],
    [
     "რა არის WKT?",
     "What is WKT?",
     [
      "რასტრის ფორმატი|A raster format",
      "გეომეტრიის ტექსტური ჩანაწერი|A text form of geometry",
      "ინდექსის ტიპი|An index type"
     ],
     1,
     {
      "ka": "მაგალითად `POINT(41.64 41.64)`.",
      "en": "For example `POINT(41.64 41.64)`."
     }
    ]
   ]
  },
  {
   "id": "ch5",
   "title": {
    "ka": "5. სივრცული მიმართებები",
    "en": "5. Spatial relations"
   },
   "questions": [
    [
     "რას აბრუნებს `ST_Intersects`?",
     "What does `ST_Intersects` return?",
     [
      "გადაკვეთის გეომეტრიას|The intersection geometry",
      "მანძილს|A distance",
      "ჭეშმარიტს ან მცდარს|True or false"
     ],
     2,
     {
      "ka": "გეომეტრიას `ST_Intersection` აბრუნებს.",
      "en": "`ST_Intersection` returns the geometry."
     }
    ],
    [
     "500 მეტრში მყოფი ობიექტების საპოვნელად:",
     "To find features within 500 metres:",
     [
      "`ST_DWithin` `geography`-ზე|`ST_DWithin` on `geography`",
      "`ST_Touches`",
      "`ST_Equals`"
     ],
     0,
     {
      "ka": "`geography`-ზე მანძილი მეტრებშია.",
      "en": "On `geography` the distance is in metres."
     }
    ],
    [
     "რომელი პოულობს მეზობელ პოლიგონებს?",
     "Which one finds neighbouring polygons?",
     [
      "`ST_Within`",
      "`ST_Touches`",
      "`ST_Centroid`"
     ],
     1,
     {
      "ka": "საზღვარი ეხება, შიგთავსი არა.",
      "en": "Boundaries touch, interiors do not."
     }
    ]
   ]
  },
  {
   "id": "ch6",
   "title": {
    "ka": "6. ინდექსები",
    "en": "6. Indexes"
   },
   "questions": [
    [
     "სივრცული ინდექსის ტიპია:",
     "The usual spatial index type is:",
     [
      "Hash",
      "B-tree",
      "GiST"
     ],
     2,
     {
      "ka": "ის შემომსაზღვრელ მართკუთხედებზე მუშაობს.",
      "en": "It works on bounding boxes."
     }
    ],
    [
     "რომელი ბრძანება ასრულებს მოთხოვნას და აჩვენებს გეგმას?",
     "Which command runs the query and shows the plan?",
     [
      "`EXPLAIN ANALYZE`",
      "`EXPLAIN`",
      "`VACUUM`"
     ],
     0,
     {
      "ka": "მარტო `EXPLAIN` მოთხოვნას არ ასრულებს.",
      "en": "Plain `EXPLAIN` does not run the query."
     }
    ],
    [
     "ინდექსს რომელი იყენებს?",
     "Which one can use the spatial index?",
     [
      "`ST_Distance(a, b) < 500`",
      "`ST_DWithin(a, b, 500)`",
      "`ST_AsText(a) = ST_AsText(b)`"
     ],
     1,
     {
      "ka": "`ST_Distance` ყველა წყვილს ითვლის.",
      "en": "`ST_Distance` computes every pair."
     }
    ]
   ]
  },
  {
   "id": "ch7",
   "title": {
    "ka": "7. QGIS და ხედები",
    "en": "7. QGIS and views"
   },
   "questions": [
    [
     "რა არის ხედი (view)?",
     "What is a view?",
     [
      "ცხრილის ასლი|A copy of a table",
      "სარეზერვო ფაილი|A backup file",
      "შენახული `SELECT` მოთხოვნა|A saved `SELECT` query"
     ],
     2,
     {
      "ka": "ამიტომ ყოველთვის აქტუალურია.",
      "en": "So it is always current."
     }
    ],
    [
     "სად არ უნდა შეინახოთ ბაზის პაროლი?",
     "Where should you not store the database password?",
     [
      "QGIS-ის პროექტის ფაილში|In the QGIS project file",
      "QGIS authentication-ში|In QGIS authentication",
      "პაროლების მენეჯერში|In a password manager"
     ],
     0,
     {
      "ka": "პროექტი ხშირად ზიარდება.",
      "en": "Projects are often shared."
     }
    ],
    [
     "QGIS-ში ხედის დასამატებლად საჭიროა:",
     "To add a view in QGIS you need:",
     [
      "რასტრული ინდექსი|A raster index",
      "უნიკალური გასაღები და ტიპიანი გეომეტრია|A unique key and typed geometry",
      "superuser უფლება|Superuser rights"
     ],
     1,
     {
      "ka": "მაგალითად `id` და `geometry(Point, 4326)`.",
      "en": "For example `id` and `geometry(Point, 4326)`."
     }
    ]
   ]
  },
  {
   "id": "ch8",
   "title": {
    "ka": "8. პროექციები",
    "en": "8. Projections"
   },
   "questions": [
    [
     "რა განსხვავებაა `ST_Transform`-სა და `ST_SetSRID`-ს შორის?",
     "How do `ST_Transform` and `ST_SetSRID` differ?",
     [
      "არაფრით|Not at all",
      "მეორე გადაიყვანს, პირველი აწერს|The second converts, the first labels",
      "პირველი კოორდინატებს გადაიყვანს, მეორე მხოლოდ SRID-ს აწერს|The first converts coordinates, the second only labels the SRID"
     ],
     2,
     {
      "ka": "არასწორი `ST_SetSRID` მონაცემს აფუჭებს.",
      "en": "A wrong `ST_SetSRID` corrupts the meaning of the data."
     }
    ],
    [
     "ბათუმში მეტრებში გაზომვისთვის შესაფერისია:",
     "For measuring in metres in Batumi use:",
     [
      "EPSG:32637",
      "EPSG:4326",
      "EPSG:32638"
     ],
     0,
     {
      "ka": "UTM 37N ფარავს 36°–42° აღმოსავლეთ გრძედს.",
      "en": "UTM 37N covers 36° to 42° east."
     }
    ],
    [
     "გრადუსებში გამოთვლილი ფართობი:",
     "An area computed in degrees:",
     [
      "კვადრატული მეტრია|is in square metres",
      "საზომად არ გამოდგება|is not a usable measure",
      "ჰექტარია|is in hectares"
     ],
     1,
     {
      "ka": "გამოიყენეთ UTM ან `geography`.",
      "en": "Use UTM or `geography`."
     }
    ]
   ]
  },
  {
   "id": "ch9",
   "title": {
    "ka": "9. გეომეტრიის ფუნქციები",
    "en": "9. Geometry functions"
   },
   "questions": [
    [
     "რომელი წერტილია გარანტირებულად პოლიგონის შიგნით?",
     "Which point is guaranteed to be inside the polygon?",
     [
      "`ST_Centroid`",
      "`ST_StartPoint`",
      "`ST_PointOnSurface`"
     ],
     2,
     {
      "ka": "ცენტროიდი შეიძლება გარეთ აღმოჩნდეს.",
      "en": "A centroid can fall outside."
     }
    ],
    [
     "რას აკეთებს `<->` `ORDER BY`-ში?",
     "What does `<->` do in `ORDER BY`?",
     [
      "უახლოესი ობიექტებით ალაგებს|Orders by nearest first",
      "აერთიანებს გეომეტრიებს|Unions geometries",
      "ცვლის SRID-ს|Changes the SRID"
     ],
     0,
     {
      "ka": "`LIMIT n`-თან ერთად — n უახლოესი.",
      "en": "With `LIMIT n` it gives the n nearest."
     }
    ],
    [
     "გადამფარავი ბუფერების ფართობი ორჯერ რომ არ დათვალოთ:",
     "To avoid counting overlapping buffers twice:",
     [
      "ჯერ `ST_Force2D`|`ST_Force2D` first",
      "ჯერ `ST_Union`|`ST_Union` first",
      "`count(*)`"
     ],
     1,
     {
      "ka": "გაერთიანება, მერე გადაკვეთა და ფართობი.",
      "en": "Union, then intersect and measure."
     }
    ]
   ]
  },
  {
   "id": "ch10",
   "title": {
    "ka": "10. რთული გეომეტრია",
    "en": "10. Advanced geometry"
   },
   "questions": [
    [
     "რომელი აერთებს ხაზის მონაკვეთებს?",
     "Which joins line segments?",
     [
      "`ST_Buffer`",
      "`ST_MakeValid`",
      "`ST_LineMerge`"
     ],
     2,
     {
      "ka": "ხშირად `ST_Union`-ის შემდეგ.",
      "en": "Often after `ST_Union`."
     }
    ],
    [
     "DE-9IM მატრიცა აღწერს:",
     "The DE-9IM matrix describes:",
     [
      "ორი გეომეტრიის ურთიერთმიმართებას|how two geometries relate",
      "ინდექსის სტრუქტურას|the structure of an index",
      "პროექციის პარამეტრებს|projection parameters"
     ],
     0,
     {
      "ka": "მას `ST_Relate` აბრუნებს.",
      "en": "`ST_Relate` returns it."
     }
    ],
    [
     "3D სიგრძისთვის:",
     "For a 3D length use:",
     [
      "`ST_Length`",
      "`ST_3DLength`",
      "`ST_Area`"
     ],
     1,
     {
      "ka": "`ST_Length` Z-ს არ ითვალისწინებს.",
      "en": "`ST_Length` ignores Z."
     }
    ]
   ]
  },
  {
   "id": "ch11",
   "title": {
    "ka": "11. ისტორია, გამართვა, რასტრი",
    "en": "11. History, tuning and raster"
   },
   "questions": [
    [
     "ცვლილებების ისტორიას ავტომატურად ინახავს:",
     "What keeps a change history automatically?",
     [
      "ინდექსი|An index",
      "ხედი|A view",
      "ტრიგერი|A trigger"
     ],
     2,
     {
      "ka": "`AFTER INSERT OR UPDATE OR DELETE`.",
      "en": "`AFTER INSERT OR UPDATE OR DELETE`."
     }
    ],
    [
     "რას ინახავს `tstzrange`?",
     "What does `tstzrange` store?",
     [
      "დროის შუალედს|A time range",
      "ერთ თარიღს|A single date",
      "საზღვრების ჩარჩოს|A bounding box"
     ],
     0,
     {
      "ka": "ვერსიის მოქმედების დრო.",
      "en": "The validity period of a version."
     }
    ],
    [
     "რომელი ტვირთავს რასტრს ბაზაში?",
     "Which loads a raster into the database?",
     [
      "`shp2pgsql`",
      "`raster2pgsql`",
      "`pg_restore`"
     ],
     1,
     {
      "ka": "`shp2pgsql` ვექტორისთვისაა.",
      "en": "`shp2pgsql` is for vector data."
     }
    ]
   ]
  },
  {
   "id": "ch12",
   "title": {
    "ka": "12. უსაფრთხოება",
    "en": "12. Security"
   },
   "questions": [
    [
     "როგორ ჯობს უფლებების გაცემა?",
     "What is the better way to grant rights?",
     [
      "ყველას superuser|Superuser for everyone",
      "`public`-ზე ყველაფერი|Everything to `public`",
      "ჯგუფურ როლზე|To a group role"
     ],
     2,
     {
      "ka": "ჯგუფი არის `NOLOGIN` როლი.",
      "en": "A group is a `NOLOGIN` role."
     }
    ],
    [
     "რომელი ფაილი განსაზღვრავს, ვინ საიდან უკავშირდება?",
     "Which file says who may connect from where?",
     [
      "`pg_hba.conf`",
      "`postgresql.auto.conf`",
      "`pg_ident.map`"
     ],
     0,
     {
      "ka": "იქვე ირჩევა `scram-sha-256` და `hostssl`.",
      "en": "`scram-sha-256` and `hostssl` are set there."
     }
    ],
    [
     "როგორ შეამოწმებთ როლის უფლებას ცხრილზე?",
     "How do you check a role's right on a table?",
     [
      "`ST_IsValid`",
      "`has_table_privilege`",
      "`pg_size_pretty`"
     ],
     1,
     {
      "ka": "ასევე `SET ROLE`-ით ცდა.",
      "en": "Or try it with `SET ROLE`."
     }
    ]
   ]
  },
  {
   "id": "ch13",
   "title": {
    "ka": "13. სარეზერვო ასლები",
    "en": "13. Backups"
   },
   "questions": [
    [
     "რომელი ინახავს ერთი ბაზის ლოგიკურ ასლს?",
     "Which makes a logical copy of one database?",
     [
      "`pg_basebackup`",
      "`pg_upgrade`",
      "`pg_dump`"
     ],
     2,
     {
      "ka": "`pg_basebackup` მთელ სერვერს კოპირებს.",
      "en": "`pg_basebackup` copies the whole server."
     }
    ],
    [
     "რას იძლევა base backup + WAL?",
     "What do a base backup plus WAL give?",
     [
      "აღდგენას დროის არჩეულ წერტილამდე|Recovery to a chosen point in time",
      "უფრო სწრაფ ინდექსებს|Faster indexes",
      "პროექციის შეცვლას|A change of projection"
     ],
     0,
     {
      "ka": "PITR.",
      "en": "This is PITR."
     }
    ],
    [
     "როდის ვიცით, რომ ასლი ვარგისია?",
     "When do we know a backup is good?",
     [
      "როცა ფაილი შეიქმნა|When the file exists",
      "როცა აღდგენა ვცადეთ|When a restore has been tried",
      "როცა ფაილი დიდია|When the file is large"
     ],
     1,
     {
      "ka": "აღადგინეთ ცალკე ბაზაში და შეადარეთ.",
      "en": "Restore into a separate database and compare."
     }
    ]
   ]
  },
  {
   "id": "ch14",
   "title": {
    "ka": "14. რეპლიკაცია",
    "en": "14. Replication"
   },
   "questions": [
    [
     "ლოგიკური რეპლიკაცია რას არ გადაიტანს ავტომატურად?",
     "What does logical replication not copy automatically?",
     [
      "ახალ სტრიქონებს|New rows",
      "განახლებულ სტრიქონებს|Updated rows",
      "სქემას (ცხრილების სტრუქტურას)|The schema (table definitions)"
     ],
     2,
     {
      "ka": "ცხრილები გამომწერთან წინასწარ იქმნება.",
      "en": "Tables are created on the subscriber first."
     }
    ],
    [
     "მიტოვებული რეპლიკაციის სლოტი:",
     "An abandoned replication slot:",
     [
      "დისკს ავსებს WAL-ით|fills the disk with WAL",
      "ცხრილებს შლის|deletes tables",
      "უვნებელია|is harmless"
     ],
     0,
     {
      "ka": "აკონტროლეთ `pg_replication_slots`.",
      "en": "Watch `pg_replication_slots`."
     }
    ],
    [
     "არის თუ არა რეპლიკა სარეზერვო ასლი?",
     "Is a replica a backup?",
     [
      "კი, ყოველთვის|Yes, always",
      "არა|No",
      "კი, თუ სინქრონულია|Yes, if synchronous"
     ],
     1,
     {
      "ka": "შეცდომით წაშლაც რეპლიცირდება.",
      "en": "An accidental delete replicates too."
     }
    ]
   ]
  }
 ]
});
