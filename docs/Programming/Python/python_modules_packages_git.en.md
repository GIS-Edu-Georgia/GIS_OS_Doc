# Additional topics, part 2

## Modules in Python
A **module** is a Python file (`.py`) that contains variables, functions and classes.  
Modules let us split code into logical parts.

### The import statement
```python
import math

print(math.sqrt(16))   # 4.0
```

### The from … import statement
```python
from math import sqrt, pi

print(sqrt(25))    # 5.0
print(pi)          # 3.14159...
```

### Aliases
```python
import numpy as np
```

---

## Finding and reloading modules
Python looks for modules in the paths listed in `sys.path`.

```python
import sys
print(sys.path)
```

Reloading a module (`reload`) is useful in an interactive environment:
```python
import importlib
import mymodule

importlib.reload(mymodule)
```

---

## Packages
A **package** is a directory that contains several modules and an `__init__.py` file.  
This lets code be organized in larger projects.

Example structure:
```
mypackage/
    __init__.py
    module1.py
    module2.py
```

Usage:
```python
from mypackage import module1
```

---

## Version control systems
**Version control (VCS)** – lets you keep the history of the code, work as a team and control changes.

### Git – the most popular system
Basic operations:
```bash
git init                 # create a new repository
git clone URL            # download a project
git status               # check the state
git add file.py          # stage changes
git commit -m "msg"      # commit
git push                 # upload
git pull                 # update
```

### GitHub/GitLab/Bitbucket
Online platforms built on Git that make collaboration easier.

---

## Summary lecture
In this part we studied:
- modules and importing them (`import`, `from … import`, aliases)
- finding and reloading modules (`importlib.reload`)
- package structure (`__init__.py`)
- version control systems (Git)
- Git's basic operations and their use in team projects

---

## [1] Practical exercise #5

**Task:**  
1. Create a package named `geometry` containing the module `area.py`.  
2. In `area.py`, define the function `rectangle_area(a, b)`.  
3. From the main program (`main.py`), use this package with `import` and print the area of a rectangle.  
4. Create a Git repository, commit, and upload it to GitHub.

### Structure
```
geometry/
  ├── geometry/
  │   ├── __init__.py
  │   └── area.py
  ├── main.py
  ├── README.md
```

### area.py
```python
def rectangle_area(a, b):
    return a * b
```

### main.py
```python
from geometry import area

print("Rectangle area =", area.rectangle_area(5, 10))
```

### Git operations
```bash
git init
git add .
git commit -m "Initial commit - geometry package"
git branch -M main
git remote add origin https://github.com/user/geometry.git
git push -u origin main
```

---

## Discussion and analysis
- Packages in Python let you structure a project.  
- `import` and `from … import` are needed to reuse code.  
- Git keeps the history of code changes and enables collaboration.  
- In this exercise the student learns: **creating a package**, **importing a module**, **working with Git** and **uploading to GitHub**.
