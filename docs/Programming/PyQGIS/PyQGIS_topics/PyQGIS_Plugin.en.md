# Creating a QGIS plugin and your own repository

This page builds a small but complete plugin, **Layer Passport**: one table of every vector layer in the project, with notes on what to fix before analysis. It is then published from its own repository.

[layer_passport.zip](../sample_data/topic_15/layer_passport.zip){ .md-button .md-button--primary download }
[Practice data (ZIP)](../sample_data/topic_06/topic06_data.zip){ .md-button }

![Layer Passport window, Georgian interface](layer_passport_ka.png)

```mermaid
flowchart LR
    A[Idea] --> B[Plugin folder]
    B --> C[Test in QGIS]
    C --> D[Documentation]
    D --> E[GitHub repository]
    E --> F[Release: ZIP]
    F --> G[plugins.xml]
    G --> H[Install from QGIS]
```

## Install

=== "From our repository"

    1. `Plugins → Manage and Install Plugins → Settings`.
    2. Under **Plugin repositories** choose **Add…**, any name, URL:

        ```text
        https://osdoc.qgis.ge/Programming/PyQGIS/sample_data/topic_15/plugins.xml
        ```

    3. On the `All` tab find **Layer Passport** → **Install Plugin**.

    QGIS will then offer new versions of the plugin by itself.

=== "From the ZIP file"

    `Plugins → Manage and Install Plugins → Install from ZIP`, choose `layer_passport.zip` → **Install Plugin**.

Then: `Vector → Layer Passport`. The window follows the QGIS language (Georgian or English).

## What it shows

| Column | Meaning |
|---|---|
| Geometry, Features, Fields, CRS | what the layer holds |
| Empty | features without geometry |
| Invalid | geometries that fail the GEOS validity test |
| NULL | empty attribute values |
| Notes | what needs fixing |

Layers are only read, never changed. The table can be saved as CSV. In the picture above every layer is in degrees (EPSG:4326), so reproject before measuring area or length.

## How a plugin is put together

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

- `__init__.py`: QGIS calls `classFactory(iface)` and receives the plugin object.
- `initGui` adds the menu entry and icon; `unload` **removes everything** it added.
- The logic (`inspector.py`) is separate from the interface, so it can be tested without the QGIS window.

[Plugin Builder](https://plugins.qgis.org/plugins/pluginbuilder3/) can generate a skeleton for a new plugin, and [Plugin Reloader](https://plugins.qgis.org/plugins/plugin_reloader/) reloads it while you test.

## Your own GitHub repository

You need [git](https://git-scm.com/) and the [GitHub CLI](https://cli.github.com/) (`gh auth login`). First put your own `author`, `email`, `homepage`, `repository` and `tracker` into `metadata.txt`.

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

!!! warning "A public repository"
    Check `git status` before uploading: passwords, tokens, personal data and large data files must not end up in the repository.

## Your own plugin repository

For QGIS a repository is one XML file on the web that points to the ZIP:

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

Save it as `plugins.xml` in the root of the repository and push it. The URL to add in QGIS is:

```text
https://raw.githubusercontent.com/USER/layer-passport/main/plugins.xml
```

A new version changes three things together: `version` in `metadata.txt`, `version` and `download_url` in `plugins.xml`, and a new release.

## Publishing in the official catalogue

Uploading to [plugins.qgis.org](https://plugins.qgis.org/docs/publish) needs an OSGeo account and approval by a moderator. Main requirements:

- `metadata.txt`: `name`, `qgisMinimumVersion`, `description`, `about`, `version`, `author`, `email`, `repository`; working `homepage` and `tracker` links too;
- a `LICENSE` file (no extension) with a licence compatible with GPLv2+;
- a ZIP of at most 25 MB without binaries, `__pycache__` or `.git`.

## Documentation with AI help

```text
Here are the code and metadata.txt of a QGIS plugin. Write a README:
what it does, how to install it, the table columns, limitations.
Do not invent features that are not in the code.
```

Check the answer:

- [ ] every button and column it describes exists
- [ ] the menu path and minimum QGIS version are right
- [ ] the version matches `metadata.txt`
- [ ] you followed the instructions on a clean QGIS profile
- [ ] the text contains no personal data

## Source code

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

## Exercises

1. Add an extent column and release version 1.1.0.
2. Add a button that selects the invalid features of the chosen layer.
3. Create your own repository and install the plugin in QGIS from your URL.
