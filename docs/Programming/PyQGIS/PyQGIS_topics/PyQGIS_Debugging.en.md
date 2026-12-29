# Checking and debugging a script

**PyQGIS Script Doctor** is a small QGIS plugin: it reads a Python script, finds common mistakes and suggests how to fix each one. The script is **never run**, only read, so your layers and files stay untouched.

![PyQGIS Script Doctor (Georgian interface): the script above, findings and recommendations below](script_doctor_ka.png){ width="700" }

[Download the plugin (ZIP)](../sample_data/topic_13/script_doctor.zip){ .md-button .md-button--primary }
[Practice script](../sample_data/topic_13/broken_script.py){ .md-button download }

## Installation

1. Download `script_doctor.zip` (do not unpack it).
2. In QGIS: `Plugins → Manage and Install Plugins → Install from ZIP`.
3. Choose the file and press **Install Plugin**.
4. **PyQGIS Script Doctor** appears on the toolbar.

Requires QGIS 3.28 or newer (tested on 3.44, Linux). Messages follow the QGIS language: Georgian or English.

## Usage

1. Paste code into the upper field or press **Open file…**
2. Press **Check**.
3. Clicking a finding selects that line of the code.
4. Fix it and check again.

```mermaid
flowchart TD
    A[Script] --> B{Syntax correct?}
    B -->|no| C[First syntax error and advice]
    C --> A
    B -->|yes| D[Names, classes, Processing, layers]
    D --> E[List: line, finding, advice]
    E --> A
```

## What it checks

| Check | Example | Level |
|---|---|---|
| Syntax | unclosed quote or bracket, missing `:`, indentation | error |
| Undefined name | `lenght` instead of `length` | error |
| Method that does not exist | `QgsProject.instence()` | error |
| Processing algorithm and parameter | `native:bufer`, `OVERLY` | error |
| `QVariant` type | `QVariant.int` | error |
| CRS string | `'EPSG 32638'` | error |
| Layer without `isValid()` | wrong path | warning |
| `mapLayersByName(...)[0]` | the layer is not in the project | warning |
| `startEditing()` without `commitChanges()` | changes are lost | warning |
| Windows path without `r` | `'C:\gis\tbilisi'` | warning |
| Style | `== None`, `except:`, a `Qgs...` class not imported | tip |

The list of algorithms and classes is read from your own QGIS, so algorithms of installed plugins are checked too.

!!! warning "What it cannot see"
    The plugin does not run the code. It cannot find a logic mistake (such as a distance in degrees instead of metres), a missing field in the attribute table or bad data. "No problems found" does not prove that a script is correct. For errors raised at run time see [common errors](../Theory/Error_handling.md) (in Georgian).

## Practice

`broken_script.py` contains planted mistakes. Find them yourself first, then compare with the plugin.

```python
--8<-- "docs/Programming/PyQGIS/sample_data/topic_13/broken_script.py"
```

??? success "Corrected version"
    ```python
    --8<-- "docs/Programming/PyQGIS/sample_data/topic_13/fixed_script.py"
    ```

**Further:**

1. Remove the `:` at the end of the `for` line and see what the plugin says.
2. Think of a mistake the plugin cannot find and explain why.
3. Add your own check to `checker.py`.

## How it is built

| File | What it does |
|---|---|
| `metadata.txt` | plugin name, version, minimum QGIS version |
| `__init__.py` | `classFactory`: where loading starts |
| `plugin.py` | the button and the side panel |
| `checker.py` | the checks, using Python's `ast` module, independent of QGIS |

??? note "checker.py"
    ```python
    --8<-- "plugins/script_doctor/checker.py"
    ```

??? note "plugin.py"
    ```python
    --8<-- "plugins/script_doctor/plugin.py"
    ```
