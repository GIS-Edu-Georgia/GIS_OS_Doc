# PyQGIS online

Run PyQGIS examples in the browser without installing anything. The notebooks open on [Binder](https://mybinder.org): a temporary server with a ready environment where QGIS is already installed.

To work on your own computer see [setting up Jupyter Notebook and the QGIS plugin](installation.md).

## How it works

1. Choose a notebook and press the **Launch Binder** button.
2. The first load of the environment takes a few minutes. Later starts are faster.
3. Run the cells in order (**Shift+Enter**).

## Binder, Colab or your own computer?

There are buttons at the top of each notebook:

| Button | What it does | Keep in mind |
|---|---|---|
| **Binder** | opens a ready environment with QGIS installed | no account needed; the first load is slow |
| **Open in Colab** | opens in Google Colab | needs a Google account; the first cell installs QGIS (experimental) |
| **Download** | the `.ipynb` file on your computer | you have to [set up the environment](installation.md) |

The database notebook needs a PostGIS server, which neither Binder nor Colab has.

## Limitations

- The session is temporary. Changes are kept only while the tab is open, so download the files you need.
- Resources (memory and time) are limited; it is not meant for large data.
- The environment has no screen: a map window does not open; results appear as text or images.

## Notebooks

- [Checking the PyQGIS environment](pyqgis_binder_test.ipynb): buffer, CRS transformation, memory layer, Processing.
- [Population density (ipyleaflet)](population_density_ipyleaflet.ipynb)
- [Buffer, Dissolve and Clip (PyQGIS + ipyleaflet)](buffer_dissolve_clip_ipyleaflet.ipynb): 2024 census and OSM data.
- [Merging vector features (PyQGIS + Folium)](merge_features_folium.ipynb): joining split roads and rivers, building regions.
- [Working with a database (PyQGIS + PostGIS)](database_postgis.ipynb): needs your own PostGIS server; does not run in Binder.
- [DEM, slope and aspect (PyQGIS + leafmap)](dem_slope_aspect_leafmap.ipynb): a DEM from contours, slope analysis and the relief of Georgia.
- [Raster statistics (PyQGIS + geemap)](raster_statistics_geemap.ipynb): band statistics, elevation belts, zonal statistics.
- [Raster calculator (PyQGIS + Folium)](raster_calculator_folium.ipynb): extracting zones by slope and aspect.
