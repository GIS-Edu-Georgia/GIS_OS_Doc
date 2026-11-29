# The PEP 8 style guide and PyPI - Python standards

## Introduction

Good code is not just working code - it must be **understandable**, **consistent** and **maintainable**. Python has an official style guide and a powerful package ecosystem.

---

## 1. PEP 8 - the Python Style Guide

### What is a PEP?

**PEP** (Python Enhancement Proposal) - a proposal for improving Python. **PEP 8** is the official guide to writing Python code.

### Why does PEP 8 matter?

- 📖 **Readability** - others can easily find their way around your code
- 🤝 **Collaboration** - teamwork becomes more effective
- 🔧 **Maintainability** - changing and updating code becomes easier
- 💼 **Professionalism** - every professional follows standards

---

## 2. The main PEP 8 rules

### 2.1 Indentation

**Rule**: use **4 spaces** (not tabs!)

```python
# ✅ correct
def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count

# ❌ wrong (2 spaces)
def calculate_average(numbers):
  total = sum(numbers)
  return total / len(numbers)
```

### 2.2 Maximum line length

**Rule**: at most **79 characters** per line

```python
# ✅ correct - breaking a long line
def process_user_data(user_id, username, email, 
                     phone_number, address):
    pass

# or like this
result = some_function(
    first_argument,
    second_argument,
    third_argument
)

# ❌ wrong - a line that is too long
def process_user_data(user_id, username, email, phone_number, address, city, country, postal_code):
    pass
```

### 2.3 Naming conventions

```python
# ✅ variables and functions: lowercase_with_underscores
user_name = "Giorgi"
total_price = 100

def calculate_total_price():
    pass

# ✅ classes: CapitalizedWords (PascalCase)
class UserAccount:
    pass

class ShoppingCart:
    pass

# ✅ constants: UPPERCASE_WITH_UNDERSCORES
MAX_CONNECTIONS = 100
PI = 3.14159
DATABASE_URL = "localhost:5432"

# ❌ wrong
UserName = "Giorgi"  # a variable should not be PascalCase
def CalculatePrice():  # a function should not be PascalCase
    pass
```

### 2.4 Blank lines

```python
# ✅ correct - 2 blank lines between classes and functions
class Student:
    pass


class Teacher:
    pass


def calculate_grade():
    pass


def print_report():
    pass


# ✅ 1 blank line between methods in a class
class Person:
    def __init__(self, name):
        self.name = name
    
    def greet(self):
        return f"Hello, {self.name}"
    
    def goodbye(self):
        return f"Goodbye, {self.name}"
```

### 2.5 Imports

```python
# ✅ correct - each import on its own line
import os
import sys
import json

# ✅ grouped imports
from collections import defaultdict, Counter
from typing import List, Dict, Optional

# ✅ the order of imports:
# 1. the standard library
import os
import sys

# 2. third-party packages
import numpy as np
import pandas as pd

# 3. local imports
from myapp.models import User
from myapp.utils import helper

# ❌ wrong
import os, sys, json  # not on one line
```

### 2.6 Whitespace

```python
# ✅ correct
x = 5
y = x + 10
my_list = [1, 2, 3]
result = function(arg1, arg2)

# ❌ wrong - extra or missing spaces
x=5
y = x+10
my_list = [ 1,2,3 ]
result = function (arg1,arg2)

# ✅ around operators
income = salary + bonus - tax
is_valid = (age >= 18) and (has_id == True)

# ✅ arguments
def function(arg1, arg2, arg3):
    pass
```

### 2.7 Comments

```python
# ✅ correct - a clear comment
# Calculate the average score of all students
def calculate_average(scores):
    return sum(scores) / len(scores)

# ✅ docstring - function documentation
def calculate_discount(price, discount_percent):
    """
    Calculate final price after applying discount.
    
    Args:
        price (float): Original price
        discount_percent (float): Discount percentage (0-100)
    
    Returns:
        float: Final price after discount
    """
    discount = price * (discount_percent / 100)
    return price - discount

# ❌ wrong - a redundant comment
x = x + 1  # Increment x by 1
```

---

## 3. Style guide checkers

### 3.1 Popular tools

#### **pycodestyle** (formerly pep8)
The simplest PEP 8 checker

```bash
# installation
pip install pycodestyle

# usage
pycodestyle myfile.py
pycodestyle myproject/
```

#### **flake8** - the most popular
pycodestyle + pyflakes + mccabe complexity

```bash
# installation
pip install flake8

# usage
flake8 myfile.py

# configuration in a .flake8 file
[flake8]
max-line-length = 88
exclude = .git,__pycache__,venv
```

#### **pylint** - the most complete
Covers PEP 8 + code quality checks

```bash
# installation
pip install pylint

# usage
pylint myfile.py

# a score from 0 to 10
```

#### **black** - an automatic formatter
"The Uncompromising Code Formatter"

```bash
# installation
pip install black

# usage - formats automatically
black myfile.py
black myproject/

# check without changing anything
black --check myfile.py
```

#### **autopep8** - automatic fixes

```bash
# installation
pip install autopep8

# usage
autopep8 --in-place myfile.py
```

### 3.2 A practical example

```python
# ❌ PEP 8 violations
def calculatePrice(items,discount=0,tax= 0.1 ):
    total=0
    for item in items:
        total+=item['price']
    if discount>0:
        total=total-discount
    total=total*(1+tax)
    return total

# ✅ PEP 8 compliant
def calculate_price(items, discount=0, tax=0.1):
    """
    Calculate total price with discount and tax.
    
    Args:
        items (list): List of item dictionaries
        discount (float): Discount amount
        tax (float): Tax rate (default 0.1)
    
    Returns:
        float: Final price
    """
    total = 0
    
    for item in items:
        total += item['price']
    
    if discount > 0:
        total = total - discount
    
    total = total * (1 + tax)
    return total
```

### 3.3 Comparing the checkers

| Tool | What it does | Difficulty | Recommendation |
|------|-------------|----------|--------------|
| **pycodestyle** | PEP 8 checks | easy | for beginners |
| **flake8** | PEP 8 + errors | medium | for everyone |
| **pylint** | full analysis | hard | for projects |
| **black** | auto-formatting | easy | for everyone |
| **autopep8** | auto-fixing | easy | for quick fixes |

---

## 4. PyPI - the Python Package Index

### What is PyPI?

**PyPI** (Python Package Index) - the official repository of Python packages. It contains **500,000+** packages!

🌐 Website: https://pypi.org

### 4.1 pip - the package manager

**pip** is Python's official package manager.

```bash
# install a package
pip install requests
pip install numpy pandas matplotlib

# a specific version
pip install django==4.2.0
pip install "flask>=2.0.0"

# install from requirements.txt
pip install -r requirements.txt

# remove a package
pip uninstall requests

# list of installed packages
pip list

# information about a package
pip show requests

# upgrade packages
pip install --upgrade requests
```

### 4.2 requirements.txt

A file listing the project's dependencies:

```text
# requirements.txt
django==4.2.0
requests>=2.28.0
pandas>=1.5.0
numpy==1.24.0
matplotlib>=3.7.0
```

Generating it:
```bash
# save all installed packages
pip freeze > requirements.txt

# install from requirements
pip install -r requirements.txt
```

### 4.3 Popular packages

#### Data analysis
```bash
pip install numpy      # numerical computing
pip install pandas     # data analysis
pip install matplotlib # visualization
```

#### Web development
```bash
pip install django     # Full-stack framework
pip install flask      # Micro framework
pip install fastapi    # Modern API framework
```

#### Machine learning
```bash
pip install scikit-learn  # ML algorithms
pip install tensorflow    # Deep Learning
pip install pytorch       # Deep Learning
```

#### Utilities
```bash
pip install requests   # HTTP requests
pip install beautifulsoup4  # Web scraping
pip install pillow     # Image processing
```

---

## 5. Virtual environments

### Why do we need them?

Each project needs different packages and versions. A virtual environment creates an isolated environment.

### 5.1 venv - built into Python

```bash
# create a virtual environment
python -m venv myenv

# activate (Windows)
myenv\Scripts\activate

# activate (Linux/Mac)
source myenv/bin/activate

# deactivate
deactivate
```

### 5.2 A practical example

```bash
# start a project
mkdir my_project
cd my_project

# create a virtual environment
python -m venv venv

# activate it
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# install packages
pip install flask requests

# save requirements.txt
pip freeze > requirements.txt

# finish working
deactivate
```

---

## 6. Parallels with other languages

### Comparing package managers

| Language | Package manager | Repository | Example |
|-----|----------------|--------------|----------|
| **Python** | pip | PyPI | `pip install requests` |
| **JavaScript** | npm / yarn | npm registry | `npm install express` |
| **Java** | Maven / Gradle | Maven Central | `maven: org.springframework` |
| **Ruby** | gem | RubyGems | `gem install rails` |
| **PHP** | Composer | Packagist | `composer require laravel` |
| **Rust** | Cargo | crates.io | `cargo add serde` |
| **Go** | go get | pkg.go.dev | `go get github.com/gin-gonic/gin` |
| **C#** | NuGet | NuGet Gallery | `dotnet add package Newtonsoft.Json` |

### Parallel concepts

```bash
# Python
pip install requests
pip freeze > requirements.txt
python -m venv venv

# JavaScript (npm)
npm install axios
npm list --depth=0 > package.json
# node_modules/ (the equivalent of a virtual env)

# Ruby
gem install rails
gem list > Gemfile
bundle install

# PHP
composer require symfony/http-foundation
composer.json
composer install
```

---

## 7. Practical exercises

### Exercise 1: fixing PEP 8

Fix the following code according to the PEP 8 standard:

```python
# ❌ wrong code
def calculateTotalPrice(items,discount=0):
    total=0
    for item in items:
        total+=item['price']
    if discount>0:total=total-discount
    return total

class student:
    def __init__(self,name,age):
        self.Name=name
        self.Age=age

# your corrected version here:
```

<details>
<summary>Answer</summary>

```python
# ✅ correct code
def calculate_total_price(items, discount=0):
    """Calculate total price with optional discount."""
    total = 0
    
    for item in items:
        total += item['price']
    
    if discount > 0:
        total = total - discount
    
    return total


class Student:
    """Represents a student with name and age."""
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
```
</details>

### Exercise 2: practising with a virtual environment

Create a project with a virtual environment:

```bash
# 1. create a folder "weather_app"
# 2. create a virtual environment
# 3. install requests and beautifulsoup4
# 4. save requirements.txt
# 5. write a simple script that uses requests

# your commands here:
```

### Exercise 3: using flake8

```bash
# 1. install flake8
# 2. create a test.py file with PEP 8 violations
# 3. run flake8 and fix every error
```

---

## 8. Best practices

### 8.1 Project structure

```
my_project/
│
├── venv/                  # Virtual environment (not in git!)
├── src/                   # Source code
│   ├── __init__.py
│   ├── main.py
│   └── utils.py
├── tests/                 # Tests
│   ├── test_main.py
│   └── test_utils.py
├── requirements.txt       # Dependencies
├── .gitignore            # Git ignore file
├── README.md             # Documentation
└── setup.py              # Package setup
```

### 8.2 An example .gitignore

```text
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Virtual Environment
venv/
env/
ENV/

# IDEs
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db
```

### 8.3 Tips

1. **Always** use a virtual environment
2. **Always** keep a requirements.txt
3. **Run** flake8 or black to check your code
4. **Write** docstrings for functions
5. **Use** type hints (Python 3.5+)

```python
from typing import List, Dict, Optional

def process_data(items: List[Dict], 
                 limit: Optional[int] = None) -> Dict:
    """
    Process data items.
    
    Args:
        items: List of data dictionaries
        limit: Optional limit for processing
    
    Returns:
        Processed data dictionary
    """
    pass
```

---

## 9. Additional resources

### Official documentation
- 📘 PEP 8: https://pep8.org
- 📦 PyPI: https://pypi.org
- 🐍 Python Docs: https://docs.python.org

### Tools
- 🔧 flake8: https://flake8.pycqa.org
- ⚫ black: https://black.readthedocs.io
- 📊 pylint: https://pylint.org

### Learning materials
- Real Python: https://realpython.com
- Python Package Index Guide: https://packaging.python.org

---

## Conclusion

✅ **PEP 8** - your code should be clean and consistent

✅ **Style checkers** - use flake8 and black

✅ **PyPI** - a huge library of packages

✅ **Virtual environments** - an isolated environment for each project

✅ **pip** - a simple and powerful package manager

Good style and proper package management are the mark of a professional developer! 🚀
