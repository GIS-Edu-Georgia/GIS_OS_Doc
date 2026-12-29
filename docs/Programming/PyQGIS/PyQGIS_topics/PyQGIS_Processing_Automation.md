# QGIS ბრძანების შექმნა და ავტომატიზაცია

ამ გვერდზე ერთი სკრიპტი ხდება QGIS-ის ბრძანება: ჩანს Processing Toolbox-ში, მუშაობს ბევრ შრეზე ერთად და ეშვება ტერმინალიდან, QGIS-ის ფანჯრის გარეშე.

[prepare_layer.py](../sample_data/topic_14/prepare_layer.py){ .md-button .md-button--primary download }
[batch_prepare.py](../sample_data/topic_14/batch_prepare.py){ .md-button download }
[სავარჯიშო მონაცემი (ZIP)](../sample_data/topic_06/topic06_data.zip){ .md-button }

```mermaid
flowchart LR
    A[ამოცანა] --> B[Processing სკრიპტი]
    B --> C[Processing Toolbox]
    B --> D[Batch Processing]
    B --> E[qgis_process]
    E --> F[batch_prepare.py]
    B --> G[დოკუმენტაცია]
    G --> H[git + GitHub CLI]
```

## ბრძანება: prepare_layer

ანალიზამდე შრეს ხშირად ერთი და იგივე მომზადება სჭირდება. სკრიპტი ამას ერთ ნაბიჯად აქცევს:

| ნაბიჯი | |
|---|---|
| 1. `native:fixgeometries` | არასწორი გეომეტრიის გასწორება |
| 2. `native:reprojectlayer` | გადაპროექტება მეტრებიან სისტემაში (ნაგულისხმევად EPSG:32638) |
| 3. `native:fieldcalculator` | ველი `area_km2` (პოლიგონი) ან `length_km` (ხაზი); წერტილს ველი არ ემატება |

## 1. Processing Toolbox-ში დამატება

1. ჩამოტვირთე `prepare_layer.py`.
2. `Processing → Toolbox`, ზედა ზოლში Python-ის ხატულა → **Add Script to Toolbox…**
3. აირჩიე ფაილი. ბრძანება გამოჩნდება ჯგუფში **Scripts → GIS OS Docs**.
4. ორჯერ დააჭირე, აირჩიე შრე და **Run**.

სკრიპტი `QgsProcessingAlgorithm` კლასია: `initAlgorithm` აღწერს პარამეტრებს (QGIS მათგან თვითონ აწყობს ფანჯარას), `processAlgorithm` ასრულებს ნაბიჯებს, `shortHelpString` კი დახმარების ტექსტია.

## 2. Batch Processing ფანჯრიდან

Toolbox-ში ბრძანებაზე მარჯვენა ღილაკი → **Execute as Batch Process…** თითო სტრიქონი ერთი გაშვებაა: შეავსე `INPUT` და `OUTPUT` (ან **Autofill** ერთდროულად რამდენიმე შრისთვის). შევსებული ცხრილი შეგიძლია JSON ფაილად შეინახო და მერე ისევ გახსნა.

## 3. ტერმინალიდან: qgis_process

`qgis_process` QGIS-თან ერთად ინსტალირდება. Windows-ზე გამოიყენე **OSGeo4W Shell**, ბრძანება კი `qgis_process-qgis` ან `qgis_process-qgis-ltr`. ნახე ხელმისაწვდომი ალგორითმები, დახმარება და გაუშვი სკრიპტი იმ საქაღალდიდან, სადაც ის დევს:

```bash
qgis_process list
```

```bash
qgis_process help prepare_layer.py
```

```bash
qgis_process run prepare_layer.py -- "INPUT=topic06.gpkg|layername=roads" TARGET_CRS=EPSG:32638 OUTPUT=roads_utm.gpkg
```

`--`-ის შემდეგ პარამეტრები `სახელი=მნიშვნელობა` სახით იწერება. შრის სახელის მქონე ბილიკი ბრჭყალებში ჩასვი, რადგან `|` ტერმინალისთვის განსაკუთრებული სიმბოლოა.

### საქაღალდის ყველა შრე ერთად

`batch_prepare.py` საქაღალდეში პოულობს `.gpkg`, `.shp` და `.geojson` ფაილებს და თითო შრეზე იგივე ბრძანებას უშვებს. ორივე სკრიპტი ერთ საქაღალდეში დადე, გახსენი ZIP `data` საქაღალდეში და გაუშვი:

```bash
python3 batch_prepare.py data prepared --crs EPSG:32638
```

ერთი შრის შეცდომა დანარჩენებს არ აჩერებს. შედეგი `prepared/report.csv`-ში იწერება, ხოლო თუ რომელიმე ვერ შესრულდა, პროგრამა 1 კოდით სრულდება (ეს საჭიროა, როცა სკრიპტს სხვა ავტომატიზაცია იძახებს).

## 4. დოკუმენტაცია AI-ის დახმარებით

AI ასისტენტი კარგ მონახაზს წერს, თუ კოდს და მკაფიო მოთხოვნას მისცემ:

!!! example "მოთხოვნის ნიმუში"
    აი ჩემი QGIS Processing სკრიპტი (ჩასვი კოდი). დაწერე README.md: რას აკეთებს, მოთხოვნები, ინსტალაცია, პარამეტრების ცხრილი, qgis_process-ის მაგალითი და შეზღუდვები. ნუ დაამატებ შესაძლებლობას, რომელიც კოდში არ ჩანს.

მონახაზი აუცილებლად გადაამოწმე:

- [ ] ყველა ბრძანება შენ თვითონ გაუშვი;
- [ ] პარამეტრების სახელები ემთხვევა `qgis_process help`-ის პასუხს;
- [ ] არ არის გამოგონილი ფუნქცია, ბმული ან ვერსია;
- [ ] მითითებულია მონაცემის წყარო და ლიცენზია;
- [ ] პაროლი, გასაღები ან პირადი ბილიკი არ წერია.

AI-ს არ გაუგზავნო კონფიდენციალური კოდი ან პირადი მონაცემი.

## 5. საჯარო გამოქვეყნება CLI-ით

საჭიროა [Git](https://git-scm.com/) და [GitHub CLI](https://cli.github.com/) და GitHub ანგარიში. საქაღალდეში უნდა იდოს ორი სკრიპტი, `README.md` და `LICENSE` (ლიცენზიის არჩევაში დაგეხმარება [choosealicense.com](https://choosealicense.com/)).

```bash
git init -b main
```

```bash
git add prepare_layer.py batch_prepare.py README.md LICENSE
```

```bash
git commit -m "Add prepare_layer Processing command"
```

```bash
gh auth login
```

```bash
gh repo create qgis-prepare-layer --public --source=. --push
```

!!! warning "გამოქვეყნებამდე"
    საჯარო რეპოზიტორიას ყველა ხედავს და წაშლილი ფაილი ისტორიაში რჩება. ნახე `git status` და დაამატე მხოლოდ ის ფაილები, რომელთა გაზიარება გინდა.

## სავარჯიშოები და კოდი

1. გაუშვი ბრძანება `TARGET_CRS=EPSG:4326`-ით და წაიკითხე პასუხი. რატომ არ ითვლის გრადუსებში?
2. დაამატე პოლიგონებისთვის პერიმეტრის ველი.
3. `batch_prepare.py`-ს დაამატე `.kml` ფაილები.
4. შექმენი იგივე ნაბიჯები **Model Designer**-ში და შეადარე სკრიპტს.

??? note "prepare_layer.py"
    ```python
    --8<-- "docs/Programming/PyQGIS/sample_data/topic_14/prepare_layer.py"
    ```

??? note "batch_prepare.py"
    ```python
    --8<-- "docs/Programming/PyQGIS/sample_data/topic_14/batch_prepare.py"
    ```
