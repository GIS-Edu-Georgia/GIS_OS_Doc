# Binder environment

This folder is read by [mybinder.org](https://mybinder.org) (repo2docker) and defines
the environment in which the notebooks under `docs/Programming/PyQGIS/PyQGIS_topics/jupyter/`
run online. `environment.yml` installs QGIS (PyQGIS) from conda-forge.

PyQGIS runs headless; notebooks set `QT_QPA_PLATFORM=offscreen` themselves.
