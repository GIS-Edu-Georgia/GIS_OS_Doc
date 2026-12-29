# QGIS დანამატის (plugin) და საკუთარი რეპოზიტორიის შექმნა

ამ გვერდზე აწყობილია პატარა, მაგრამ სრული დანამატი **Layer Passport**: ერთ ცხრილში აჩვენებს პროექტის ყველა ვექტორულ შრეს და გეუბნება, რა გასასწორებელია ანალიზამდე. შემდეგ ის საკუთარ რეპოზიტორიაში ქვეყნდება.

[layer_passport.zip](../sample_data/topic_15/layer_passport.zip){ .md-button .md-button--primary download }
[სავარჯიშო მონაცემი (ZIP)](../sample_data/topic_06/topic06_data.zip){ .md-button }

![Layer Passport-ის ფანჯარა](layer_passport_ka.png)

```mermaid
flowchart LR
    A[იდეა] --> B[დანამატის საქაღალდე]
    B --> C[ტესტი QGIS-ში]
    C --> D[დოკუმენტაცია]
    D --> E[GitHub რეპოზიტორია]
    E --> F[Release: ZIP]
    F --> G[plugins.xml]
    G --> H[დაყენება QGIS-დან]
```

## დაყენება

=== "ჩვენი რეპოზიტორიიდან"

    1. `Plugins → Manage and Install Plugins → Settings`.
    2. **Plugin repositories** ბლოკში **Add…**, სახელი ნებისმიერი, URL:

        ```text
        https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_15/plugins.xml
        ```

    3. `All` ჩანართში მოძებნე **Layer Passport** → **Install Plugin**.

    ასე დაყენებული დანამატის ახალ ვერსიას QGIS თვითონ შემოგთავაზებს.

=== "ZIP ფაილიდან"

    `Plugins → Manage and Install Plugins → Install from ZIP`, აირჩიე `layer_passport.zip` → **Install Plugin**.

შემდეგ: `Vector → Layer Passport`.

## რას აჩვენებს

| სვეტი | მნიშვნელობა |
|---|---|
| გეომეტრია, ობიექტი, ველი, CRS | რა დევს შრეში |
| ცარიელი | ობიექტი გეომეტრიის გარეშე |
| არასწორი | გეომეტრია, რომელიც GEOS-ის შემოწმებას ვერ გადის |
| NULL | ცარიელი ატრიბუტული მნიშვნელობები |
| შენიშვნა | რა უნდა გასწორდეს |

დანამატი შრეებს მხოლოდ კითხულობს, არაფერს ცვლის. ცხრილი CSV ფაილად ინახება. ზედა სურათზე ყველა შრე გრადუსებშია (EPSG:4326), ამიტომ ფართობის ან სიგრძის გაზომვამდე გადაპროექტებაა საჭირო.

## დანამატის აგებულება

```text
layer-passport/            # repository
├── README.md
├── LICENSE
├── .gitignore
├── plugins.xml            # own plugin repository
└── layer_passport/        # this folder goes into the ZIP
    ├── metadata.txt       # name, version, author, links
    ├── __init__.py        # classFactory(iface)
    ├── plugin.py          # initGui, unload, window
    ├── inspector.py       # logic, no GUI
    ├── icon.svg
    ├── README.md
    └── LICENSE
```

- `__init__.py`: QGIS იძახებს `classFactory(iface)` ფუნქციას და იღებს დანამატის ობიექტს.
- `initGui` ამატებს მენიუს პუნქტსა და ხატულას, `unload` კი **ყველაფერს შლის**, რაც დაამატა.
- ლოგიკა (`inspector.py`) ცალკეა ინტერფეისისგან, ამიტომ QGIS-ის ფანჯრის გარეშეც იტესტება.

ახალი დანამატის ჩონჩხის გენერაცია [Plugin Builder](https://plugins.qgis.org/plugins/pluginbuilder3/)-ითაც შეიძლება, გადატვირთვა კი ტესტირებისას [Plugin Reloader](https://plugins.qgis.org/plugins/plugin_reloader/)-ით.

## საკუთარი რეპოზიტორია GitHub-ზე

საჭიროა [git](https://git-scm.com/) და [GitHub CLI](https://cli.github.com/) (`gh auth login`). `metadata.txt`-ში ჯერ შენი `author`, `email`, `homepage`, `repository` და `tracker` ჩაწერე.

```bash
mkdir layer-passport && cd layer-passport
unzip ~/Downloads/layer_passport.zip
cp layer_passport/README.md layer_passport/LICENSE .
printf '__pycache__/\n*.zip\n' > .gitignore
git init -b main
git add .
git commit -m "Layer Passport 1.0.0"
gh repo create layer-passport --public --source=. --push
git archive --format=zip -o layer_passport.zip HEAD layer_passport
gh release create v1.0.0 layer_passport.zip --title "1.0.0" --notes "First release"
```

!!! warning "საჯარო რეპოზიტორია"
    ატვირთვამდე შეამოწმე `git status`: პაროლი, ტოკენი, პირადი მონაცემი და დიდი მონაცემთა ფაილი რეპოზიტორიაში არ უნდა მოხვდეს.

## საკუთარი დანამატების რეპოზიტორია

QGIS-ისთვის რეპოზიტორია ერთი XML ფაილია, რომელიც ინტერნეტში დევს და ZIP-ის მისამართს შეიცავს:

```xml
<?xml version="1.0" encoding="utf-8"?>
<plugins>
  <pyqgis_plugin name="Layer Passport" version="1.0.0">
    <description>A one-table check of every vector layer in the project</description>
    <version>1.0.0</version>
    <qgis_minimum_version>3.28</qgis_minimum_version>
    <file_name>layer_passport.zip</file_name>
    <author_name>YOUR NAME</author_name>
    <download_url>https://github.com/USER/layer-passport/releases/download/v1.0.0/layer_passport.zip</download_url>
  </pyqgis_plugin>
</plugins>
```

შეინახე `plugins.xml`-ად რეპოზიტორიის ძირში და ატვირთე. QGIS-ში დასამატებელი URL იქნება:

```text
https://raw.githubusercontent.com/USER/layer-passport/main/plugins.xml
```

ახალი ვერსიისას ერთად იცვლება სამი რამ: `version` ფაილში `metadata.txt`, `version` და `download_url` ფაილში `plugins.xml`, ახალი release.

## ოფიციალურ კატალოგში გამოქვეყნება

[plugins.qgis.org](https://plugins.qgis.org/docs/publish)-ზე ატვირთვას სჭირდება OSGeo ანგარიში და მოდერატორის დასტური. ძირითადი მოთხოვნები:

- `metadata.txt`: `name`, `qgisMinimumVersion`, `description`, `about`, `version`, `author`, `email`, `repository`; ასევე მოქმედი `homepage` და `tracker` ბმულები;
- ფაილი `LICENSE` (გაფართოების გარეშე), GPLv2+-თან თავსებადი ლიცენზია;
- ZIP არ აღემატება 25 MB-ს და არ შეიცავს ბინარულ ფაილებს, `__pycache__`-ს, `.git`-ს.

## დოკუმენტაცია AI-ის დახმარებით

```text
აი QGIS დანამატის კოდი და metadata.txt. დაწერე README ქართულად და ინგლისურად:
რას აკეთებს, როგორ დაყენდეს, ცხრილის სვეტები, შეზღუდვები.
არ მოიგონო ფუნქცია, რომელიც კოდში არ არის.
```

პასუხი გადაამოწმე:

- [ ] ყველა აღწერილი ღილაკი და სვეტი რეალურად არსებობს
- [ ] მენიუს გზა და QGIS-ის მინიმალური ვერსია სწორია
- [ ] ვერსია ემთხვევა `metadata.txt`-ს
- [ ] ინსტრუქცია სუფთა QGIS პროფილზე გაიარე
- [ ] ტექსტში არ არის პირადი მონაცემი

## საწყისი კოდი

??? note "metadata.txt"

    ```ini
    --8<-- "plugins/layer_passport/metadata.txt"
    ```

??? note "__init__.py"

    ```python
    --8<-- "plugins/layer_passport/__init__.py"
    ```

??? note "plugin.py"

    ```python
    --8<-- "plugins/layer_passport/plugin.py"
    ```

??? note "inspector.py"

    ```python
    --8<-- "plugins/layer_passport/inspector.py"
    ```

## სავარჯიშო

1. დაამატე სვეტი „მოცულობა“ (extent) და გამოუშვი ვერსია 1.1.0.
2. დაამატე ღილაკი, რომელიც არჩეული შრის არასწორ ობიექტებს მონიშნავს.
3. შექმენი საკუთარი რეპოზიტორია და დანამატი QGIS-ში შენი URL-იდან დააყენე.
