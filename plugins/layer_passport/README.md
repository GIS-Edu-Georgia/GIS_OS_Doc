# Layer Passport

QGIS plugin: one table that describes every vector layer of the open project.

| Column | Meaning |
|---|---|
| Geometry, Features, Fields, CRS | what the layer holds |
| Empty | features without geometry |
| Invalid | geometries that fail the GEOS validity test |
| NULL | empty attribute values |
| Notes | what to fix before analysis |

Install: `Plugins → Manage and Install Plugins → Install from ZIP`, then `Vector → Layer Passport`.
Layers are only read, never changed.

License: GPL-2.0-or-later (see `LICENSE`).
