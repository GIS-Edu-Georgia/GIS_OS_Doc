# Setting up Jupyter Notebook and the QGIS plugin

Most notebooks here use PyQGIS. Jupyter therefore has to see **QGIS's Python**: a separately installed "ordinary" Python fails on `import qgis`.

## Which way should I choose?

```mermaid
flowchart TD
    A{What do you need?} -->|nothing to install| B[Binder, in the browser]
    A -->|work inside the QGIS window| C[QGIS Notebook plugin]
    A -->|interactive maps| D[JupyterLab]
    D --> E[Linux]
    D --> F[Windows]
    D --> G[macOS]
    D --> H[conda, any system]
```

| Way | Advantage | Limitation |
|---|---|---|
| [Binder](index.md) | nothing to install | temporary session; no PostGIS |
| QGIS Notebook plugin | sees the open project and `iface` | no interactive maps |
| JupyterLab | maps and widgets work fully | packages are installed separately |

!!! info "What has been tested"
    The notebooks have been run on **Linux** (QGIS 3.44, Python 3.12). The Windows, macOS, Flatpak and conda instructions follow the official documentation but have **not been tested** here.

## 1. QGIS first

Download it from [qgis.org/download](https://qgis.org/download/), preferably the **LTR** version. Details: [official installation guide](https://www.qgis.org/resources/installation-guide/).

## 2. JupyterLab

=== "Linux (Ubuntu / Debian)"

    ```bash
    sudo apt install python3-venv
    python3 -m venv --system-site-packages ~/qgis-jupyter
    ~/qgis-jupyter/bin/pip install jupyterlab ipyleaflet folium leafmap geemap "numpy<2" "matplotlib-inline<0.2"
    ~/qgis-jupyter/bin/jupyter lab
    ```

    - `--system-site-packages` is required: that way the environment sees the system `qgis` module.
    - `"numpy<2"` and `"matplotlib-inline<0.2"`: newer versions are not compatible with older system libraries.
    - A `pip` warning about "dependency conflicts" with other system packages does not affect the notebooks.

=== "Windows"

    Open **OSGeo4W Shell** from the Start menu (installed with QGIS):

    ```bat
    python -m pip install --user jupyterlab ipyleaflet folium leafmap geemap
    python -m jupyterlab
    ```

    - An ordinary `cmd` or PowerShell will not work: they do not know QGIS's Python.
    - `--user` needs no administrator rights.

=== "macOS"

    The path of the Python inside QGIS differs between versions. Find it in the QGIS **Python Console** (`Plugins → Python Console`):

    ```python
    import sys
    print(sys.executable, sys.prefix)
    ```

    Then in Terminal, with the path of the `python3` you found:

    ```bash
    /Applications/QGIS.app/Contents/MacOS/bin/python3 -m pip install --user jupyterlab ipyleaflet folium leafmap geemap
    ```

    ```bash
    /Applications/QGIS.app/Contents/MacOS/bin/python3 -m jupyterlab
    ```

    If this does not work, use **conda** (next tab).

=== "conda (any system)"

    [Miniforge](https://github.com/conda-forge/miniforge) installs QGIS and Jupyter into one isolated environment. It does not touch the system QGIS.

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

    Flatpak QGIS cannot see the system Python, so packages are installed inside it:

    ```bash
    flatpak run --devel --command=pip3 org.qgis.qgis install jupyterlab ipyleaflet folium leafmap geemap --user
    ```

    ```bash
    flatpak run --devel --command=python3 org.qgis.qgis -m jupyterlab
    ```

### Checking

Run in a new notebook:

```python
from qgis.core import Qgis
print(Qgis.QGIS_VERSION)
```

If a version is printed, the environment is ready.

## 3. QGIS Notebook plugin

**Web page:** [plugins.qgis.org/plugins/qgis_notebook](https://plugins.qgis.org/plugins/qgis_notebook/) · **source code:** [github.com/opengeos/qgis-notebook-plugin](https://github.com/opengeos/qgis-notebook-plugin) (by Qiusheng Wu / OpenGeos, MIT licence) · requires QGIS 3.28 or newer.

1. In QGIS open `Plugins → Manage and Install Plugins`.
2. On the **All** tab search for `Notebook` and press **Install Plugin**.
3. If it is not listed or you want a newer version: `Settings → Plugin Repositories → Add`, URL: `https://qgis.gishub.org/plugins.xml`.
4. Open the plugin panel and load an `.ipynb` file.

The map libraries (`ipyleaflet`, `folium`, `leafmap`, `geemap`) must be installed into QGIS's Python (see above). The plugin cannot show an interactive map, so the notebooks save the map as an HTML file and open it in the browser.

## 4. PostGIS (only for the database notebook)

[PostgreSQL](https://www.postgresql.org/download/) + [PostGIS](https://postgis.net/documentation/getting_started/), or [Docker](https://docs.docker.com/get-started/get-docker/). The command is given in the [database notebook](database_postgis.ipynb).

## Common problems

| Error | Cause and solution |
|---|---|
| `No module named 'qgis'` | Jupyter runs with another Python. Install as described above. |
| `_ARRAY_API not found`, `numpy.core.multiarray failed to import` | a new NumPy with older libraries: `pip install "numpy<2"`. |
| `'RcParams' object has no attribute '_get'` | `pip install "matplotlib-inline<0.2"`. |
| text `Map(...)` instead of a map | widgets did not load: restart JupyterLab after installing. |
| `No module named pip` (Flatpak) | `flatpak run --devel --command=python3 org.qgis.qgis -m ensurepip --user` |
