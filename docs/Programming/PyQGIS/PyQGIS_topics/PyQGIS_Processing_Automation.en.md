# Creating a QGIS command and automating it

Here one script becomes a QGIS command: it appears in the Processing Toolbox, runs on many layers at once and can be started from a terminal, without the QGIS window.

[prepare_layer.py](../sample_data/topic_14/prepare_layer.py){ .md-button .md-button--primary download }
[batch_prepare.py](../sample_data/topic_14/batch_prepare.py){ .md-button download }
[Practice data (ZIP)](../sample_data/topic_06/topic06_data.zip){ .md-button }

```mermaid
flowchart LR
    A[Task] --> B[Processing script]
    B --> C[Processing Toolbox]
    B --> D[Batch Processing]
    B --> E[qgis_process]
    E --> F[batch_prepare.py]
    B --> G[Documentation]
    G --> H[git + GitHub CLI]
```

## The command: prepare_layer

A layer often needs the same preparation before analysis. The script turns it into one step:

| Step | |
|---|---|
| 1. `native:fixgeometries` | repairs invalid geometries |
| 2. `native:reprojectlayer` | reprojects to a CRS in metres (EPSG:32638 by default) |
| 3. `native:fieldcalculator` | adds `area_km2` (polygons) or `length_km` (lines); points get no field |

## 1. Adding it to the Processing Toolbox

1. Download `prepare_layer.py`.
2. `Processing → Toolbox`, the Python icon in the toolbar → **Add Script to Toolbox…**
3. Choose the file. The command appears under **Scripts → GIS OS Docs**.
4. Double-click it, choose a layer and press **Run**.

The script is a `QgsProcessingAlgorithm` class: `initAlgorithm` declares the parameters (QGIS builds the dialog from them), `processAlgorithm` does the steps and `shortHelpString` is the help text.

## 2. From the Batch Processing window

Right-click the command in the Toolbox → **Execute as Batch Process…** Each row is one run: fill in `INPUT` and `OUTPUT` (or **Autofill** several layers at once). A filled table can be saved as a JSON file and opened again.

## 3. From a terminal: qgis_process

`qgis_process` is installed with QGIS. On Windows use the **OSGeo4W Shell**; the command is `qgis_process-qgis` or `qgis_process-qgis-ltr`. List the algorithms, read the help and run the script from the folder that contains it:

```bash
qgis_process list
```

```bash
qgis_process help prepare_layer.py
```

```bash
qgis_process run prepare_layer.py -- "INPUT=topic06.gpkg|layername=roads" TARGET_CRS=EPSG:32638 OUTPUT=roads_utm.gpkg
```

After `--` parameters are written as `NAME=value`. Quote a path that names a layer, because `|` has a special meaning in a terminal.

### Every layer in a folder

`batch_prepare.py` finds `.gpkg`, `.shp` and `.geojson` files in a folder and runs the same command on every layer. Put both scripts in one folder, unpack the ZIP into `data` and run:

```bash
python3 batch_prepare.py data prepared --crs EPSG:32638
```

A failure on one layer does not stop the others. Results go to `prepared/report.csv`, and if anything failed the program ends with exit code 1 (needed when other automation calls the script).

## 4. Documentation with help from AI

An AI assistant writes a good draft when it gets the code and a clear request:

!!! example "Example request"
    Here is my QGIS Processing script (paste the code). Write README.md: what it does, requirements, installation, a table of parameters, a qgis_process example and limitations. Do not add any feature that the code does not show.

Always check the draft:

- [ ] you have run every command yourself;
- [ ] parameter names match the output of `qgis_process help`;
- [ ] no invented feature, link or version;
- [ ] the data source and licence are stated;
- [ ] no password, key or private path is in the text.

Do not send confidential code or personal data to an AI service.

## 5. Publishing from the command line

You need [Git](https://git-scm.com/), the [GitHub CLI](https://cli.github.com/) and a GitHub account. The folder should hold the two scripts, `README.md` and `LICENSE` ([choosealicense.com](https://choosealicense.com/) helps to pick one).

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

!!! warning "Before you publish"
    Everyone can see a public repository, and a deleted file stays in its history. Check `git status` and add only the files you want to share.

## Exercises and code

1. Run the command with `TARGET_CRS=EPSG:4326` and read the answer. Why does it refuse to measure in degrees?
2. Add a perimeter field for polygons.
3. Make `batch_prepare.py` accept `.kml` files.
4. Build the same steps in the **Model Designer** and compare it with the script.

??? note "prepare_layer.py"
    ```python
    --8<-- "docs/Programming/PyQGIS/sample_data/topic_14/prepare_layer.py"
    ```

??? note "batch_prepare.py"
    ```python
    --8<-- "docs/Programming/PyQGIS/sample_data/topic_14/batch_prepare.py"
    ```
