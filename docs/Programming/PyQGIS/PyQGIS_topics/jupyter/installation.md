# Jupyter Notebook-ისა და QGIS plugin-ის დაყენება

ამ კურსის notebook-ები იყენებს PyQGIS-ს. ამიტომ Jupyter-ს **QGIS-ის Python** უნდა ხედავდეს: ცალკე დაყენებული, „ჩვეულებრივი“ Python `import qgis`-ზე შეცდომას აბრუნებს.

## რომელი გზა ავირჩიო?

```mermaid
flowchart TD
    A{რა გჭირდება?} -->|არაფრის დაყენება| B[Binder, ბრაუზერში]
    A -->|მუშაობა QGIS-ის ფანჯარაში| C[QGIS Notebook plugin]
    A -->|ინტერაქტიული რუკები| D[JupyterLab]
    D --> E[Linux]
    D --> F[Windows]
    D --> G[macOS]
    D --> H[conda, ყველა სისტემაზე]
```

| გზა | უპირატესობა | შეზღუდვა |
|---|---|---|
| [Binder](index.md) | დაყენება არ სჭირდება | სესია დროებითია; PostGIS არ არის |
| QGIS Notebook plugin | ხედავს გახსნილ პროექტს და `iface`-ს | ინტერაქტიული რუკა არ ჩანს |
| JupyterLab | რუკები და ვიჯეტები სრულად მუშაობს | პაკეტები ცალკე უნდა დაყენდეს |

!!! info "რა შემოწმდა"
    notebook-ები გაშვებულია **Linux**-ზე (QGIS 3.44, Python 3.12). Windows, macOS, Flatpak და conda ინსტრუქციები ოფიციალურ დოკუმენტაციას ეყრდნობა, მაგრამ ამ კურსის ფარგლებში **არ შემოწმებულა**.

## 1. ჯერ QGIS

ჩამოტვირთე [qgis.org/download](https://qgis.org/download/)-დან, სასურველია **LTR** ვერსია. დეტალები: [ოფიციალური საინსტალაციო სახელმძღვანელო](https://www.qgis.org/resources/installation-guide/).

## 2. JupyterLab

=== "Linux (Ubuntu / Debian)"

    ```bash
    sudo apt install python3-venv
    python3 -m venv --system-site-packages ~/qgis-jupyter
    ~/qgis-jupyter/bin/pip install jupyterlab ipyleaflet folium leafmap geemap "numpy<2" "matplotlib-inline<0.2"
    ~/qgis-jupyter/bin/jupyter lab
    ```

    - `--system-site-packages` აუცილებელია: ასე გარემო ხედავს სისტემურ `qgis` მოდულს.
    - `"numpy<2"` და `"matplotlib-inline<0.2"`: ახალი ვერსიები სისტემის ძველ ბიბლიოთეკებს ვერ ეთავსება.
    - `pip`-ის გაფრთხილება „dependency conflicts“ სხვა სისტემურ პაკეტებზე notebook-ებს ხელს არ უშლის.

=== "Windows"

    Start მენიუდან გახსენი **OSGeo4W Shell** (QGIS-თან ერთად ყენდება):

    ```bat
    python -m pip install --user jupyterlab ipyleaflet folium leafmap geemap
    python -m jupyterlab
    ```

    - ჩვეულებრივი `cmd` ან PowerShell არ გამოგადგება: მათ QGIS-ის Python არ იციან.
    - `--user` ადმინისტრატორის უფლებას არ ითხოვს.

=== "macOS"

    QGIS-ის შიგნით არსებული Python-ის გზა ვერსიის მიხედვით განსხვავდება. გაიგე ის QGIS-ის **Python Console**-ში (`Plugins → Python Console`):

    ```python
    import sys
    print(sys.executable, sys.prefix)
    ```

    შემდეგ Terminal-ში, ნაპოვნი `python3`-ის გზით:

    ```bash
    /Applications/QGIS.app/Contents/MacOS/bin/python3 -m pip install --user jupyterlab ipyleaflet folium leafmap geemap
    ```

    ```bash
    /Applications/QGIS.app/Contents/MacOS/bin/python3 -m jupyterlab
    ```

    თუ ეს არ მუშაობს, გამოიყენე **conda** (შემდეგი ჩანართი).

=== "conda (ყველა სისტემა)"

    [Miniforge](https://github.com/conda-forge/miniforge) აყენებს QGIS-სა და Jupyter-ს ერთ იზოლირებულ გარემოში. სისტემურ QGIS-ს არ ეხება.

    ```bash
    conda create -n pyqgis -c conda-forge python=3.12 qgis=3.44 jupyterlab ipykernel matplotlib ipyleaflet folium leafmap geemap
    ```

    ```bash
    conda activate pyqgis
    ```

    ```bash
    jupyter lab
    ```

=== "Flatpak"

    Flatpak-ის QGIS სისტემის Python-ს ვერ ხედავს, ამიტომ პაკეტები მის შიგნით ყენდება:

    ```bash
    flatpak run --devel --command=pip3 org.qgis.qgis install jupyterlab ipyleaflet folium leafmap geemap --user
    ```

    ```bash
    flatpak run --devel --command=python3 org.qgis.qgis -m jupyterlab
    ```

### შემოწმება

ახალ notebook-ში გაუშვი:

```python
from qgis.core import Qgis
print(Qgis.QGIS_VERSION)
```

ვერსიის დაბეჭდვა ნიშნავს, რომ გარემო მზადაა.

## 3. QGIS Notebook plugin

**ვებგვერდი:** [plugins.qgis.org/plugins/qgis_notebook](https://plugins.qgis.org/plugins/qgis_notebook/) · **წყარო კოდი:** [github.com/opengeos/qgis-notebook-plugin](https://github.com/opengeos/qgis-notebook-plugin) (ავტორი Qiusheng Wu / OpenGeos, MIT ლიცენზია) · მოითხოვს QGIS 3.28-ს ან უფრო ახალს.

1. QGIS-ში გახსენი `Plugins → Manage and Install Plugins`.
2. ჩანართზე **All** მოძებნე `Notebook` და დააჭირე **Install Plugin**.
3. თუ სიაში არ ჩანს ან უფრო ახალი ვერსია გინდა: `Settings → Plugin Repositories → Add`, URL: `https://qgis.gishub.org/plugins.xml`.
4. გახსენი plugin-ის პანელი და ჩატვირთე `.ipynb` ფაილი.

რუკის ბიბლიოთეკები (`ipyleaflet`, `folium`, `leafmap`, `geemap`) QGIS-ის Python-ში უნდა იყოს დაყენებული (იხ. ზემოთ). plugin ინტერაქტიულ რუკას ვერ აჩვენებს, ამიტომ კურსის notebook-ები რუკას HTML ფაილად ინახავს და ბრაუზერში ხსნის.

## 4. PostGIS (მხოლოდ მონაცემთა ბაზის თემისთვის)

[PostgreSQL](https://www.postgresql.org/download/) + [PostGIS](https://postgis.net/documentation/getting_started/), ან [Docker](https://docs.docker.com/get-started/get-docker/). ბრძანება მოცემულია [ბაზის notebook-ში](database_postgis.ipynb).

## ხშირი პრობლემები

| შეცდომა | მიზეზი და გამოსავალი |
|---|---|
| `No module named 'qgis'` | Jupyter სხვა Python-ით არის გაშვებული. დააყენე ზემოთ აღწერილი გზით. |
| `_ARRAY_API not found`, `numpy.core.multiarray failed to import` | ახალი NumPy ძველ ბიბლიოთეკებთან: `pip install "numpy<2"`. |
| `'RcParams' object has no attribute '_get'` | `pip install "matplotlib-inline<0.2"`. |
| რუკის ნაცვლად ტექსტი `Map(...)` | ვიჯეტები არ ჩაიტვირთა: გადატვირთე JupyterLab დაყენების შემდეგ. |
| `No module named pip` (Flatpak) | `flatpak run --devel --command=python3 org.qgis.qgis -m ensurepip --user` |
