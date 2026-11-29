# Additional topics, part 1

## PEP 8 – the style guide for Python code
**PEP 8** is the official standard for the style of Python code.  
Its goal is code **consistency**, **readability** and **uniformity**.

### Main principles
- **Indentation:** 4 spaces (do not use tabs).  
- **Line length:** at most 79 characters.  
- **Names:**  
  - `lower_case_with_underscores` – variables and functions  
  - `UPPER_CASE` – constants  
  - `CamelCase` – classes  
- **Imports:** one module per line.  
- **Blank lines:** at least one blank line between functions.

```python
def calculate_area(width, height):
    return width * height
```

---

## Style guide checkers
Standards can be checked automatically with dedicated tools:

- **pycodestyle** – checks PEP 8 compliance  
- **flake8** – checks syntax, style and simple errors  
- **pylint** – broader analysis, with a quality score  
- **black** – an automatic code formatter (PEP 8 friendly)  
- **isort** – sorts imports

Example:
```bash
pip install flake8
flake8 myscript.py
```

---

## PyPI – the Python Package Index
**PyPI** is Python's official package repository.  
Programmers publish and share their libraries there.

Installing a package:
```bash
pip install requests
```

Upgrading a package:
```bash
pip install --upgrade requests
```

---

## Parallels with package managers in other languages
- **JavaScript** → npm (Node Package Manager)  
- **Java** → Maven, Gradle  
- **Ruby** → RubyGems  
- **PHP** → Composer  
- **.NET** → NuGet  

In Python, `pip` is the main tool, and it works with the PyPI repository.

---

## [1] Practical exercise

### Discussion
- Coding standards increase **the effectiveness of teamwork**.  
- **Style checkers** simplify the review process.  
- Students should understand that "working code" != "good code" – style matters.

### Task
1. Write a small module (e.g. `geometry.py`) with a function for the area of a rectangle.  
2. Run **flake8** or **black** to check the style.  
3. Create your own package and upload it to PyPI (for learning purposes you can use [TestPyPI](https://test.pypi.org/)).  

#### Package structure
```
geometry/
  ├── geometry/
  │   ├── __init__.py
  │   └── area.py
  ├── setup.py
  ├── README.md
  └── LICENSE
```

#### setup.py (example)
```python
from setuptools import setup, find_packages

setup(
    name="geometry",
    version="0.1",
    packages=find_packages(),
    install_requires=[],
    author="Your Name",
    description="Simple geometry utilities",
    url="https://github.com/yourname/geometry",
)
```

Uploading to PyPI:
```bash
pip install twine
python setup.py sdist
twine upload dist/*
```

---

## Conclusion
- PEP 8 – Python's "code of conduct" on style.  
- Checkers → help you follow the standards.  
- PyPI – the central place for sharing libraries.  
- Other languages have similar managers.  
- In practice: create a package, check its style, upload it to TestPyPI.
