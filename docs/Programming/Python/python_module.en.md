# Python modules, packages and version control

## Contents
1. [Modules](#modules)
2. [The import statement](#the_import_statement)
3. [The from statement](#the_from_statement)
4. [Finding and reloading modules](#finding_and_reloading_modules)
5. [Packages](#packages)
6. [Version control system (Git)](#version_control_system)

---

## Modules

A **module** is a Python file containing functions, classes and variables that we can use in other programs.

### Why do we need modules?

- Organizing and structuring code
- Reusing code
- Managing namespaces
- Managing large projects effectively

### Creating a module

**File: `my_math.py`**
```python
"""
This is a simple math module
"""

PI = 3.14159

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def circle_area(radius):
    """Calculate the area of a circle"""
    return PI * radius ** 2

class Calculator:
    """A simple calculator"""
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            return "Error: division by zero is not possible"
        return a / b
```

---

## The import statement

The `import` statement lets us use a module in our program.

### Example 1: importing a whole module

```python
import my_math

# using the module
result = my_math.add(5, 3)
print(f"5 + 3 = {result}")  # 5 + 3 = 8

area = my_math.circle_area(5)
print(f"Circle area: {area}")  # Circle area: 78.53975

# using the class
calc = my_math.Calculator()
print(f"4 * 7 = {calc.multiply(4, 7)}")  # 4 * 7 = 28
```

### Example 2: importing a module under another name (alias)

```python
import my_math as mm

result = mm.subtract(10, 3)
print(f"10 - 3 = {result}")  # 10 - 3 = 7
```

### Example 3: importing standard modules

```python
import math
import random
import datetime

# the math module
print(math.sqrt(16))  # 4.0
print(math.cos(0))    # 1.0

# the random module
print(random.randint(1, 10))  # a random number from 1 to 10

# the datetime module
now = datetime.datetime.now()
print(f"Current time: {now}")
```

---

## The from statement

`from` lets us import specific elements of a module.

### Example 1: importing a specific function

```python
from my_math import add, subtract

# now we can use them directly
result1 = add(5, 3)
result2 = subtract(10, 4)

print(f"5 + 3 = {result1}")   # 5 + 3 = 8
print(f"10 - 4 = {result2}")  # 10 - 4 = 6
```

### Example 2: importing all elements

```python
from my_math import *

# every function and variable is available
print(PI)  # 3.14159
print(add(2, 3))  # 5
print(circle_area(10))  # 314.159
```

⚠️ **Warning:** using `from module import *` is not recommended, because name conflicts can occur.

### Example 3: importing with an alias

```python
from my_math import circle_area as area
from my_math import Calculator as Calc

print(area(7))  # 153.93791

calculator = Calc()
print(calculator.divide(20, 4))  # 5.0
```

---

## Finding and reloading modules

### How does Python find modules?

Python looks for modules in the following places (in this order):

1. the current directory
2. the directories listed in the PYTHONPATH environment variable
3. the standard library directory

### sys.path - viewing the search paths

```python
import sys

print("Python looks for modules in these places:")
for path in sys.path:
    print(path)
```

### Adding your own path

```python
import sys

# add a new path
sys.path.append('/home/user/my_modules')

# now we can import a module from this directory
import my_custom_module
```

### Reloading a module

When we import a module for the first time, Python keeps it in memory. If we change the module and want to see the changes, we have to reload it.

```python
import importlib
import my_math

# using the module
print(my_math.add(2, 3))  # 5

# suppose we changed something in my_math.py...

# reload the module
importlib.reload(my_math)

# now the changes are visible
print(my_math.add(2, 3))
```

### The `__name__` attribute

**File: `demo.py`**
```python
def main():
    print("This is the main function")

if __name__ == "__main__":
    # this code runs only when the file is run directly
    print("The file was run directly")
    main()
else:
    # this code runs when the file is imported elsewhere
    print("The file was imported as a module")
```

---

## Packages

A **package** is a directory that contains modules and a special `__init__.py` file.

### Package structure

```
my_package/
│
├── __init__.py
├── module1.py
├── module2.py
└── subpackage/
    ├── __init__.py
    └── module3.py
```

### An example of creating a package

**Directory structure:**
```
math_tools/
├── __init__.py
├── basic.py
└── advanced.py
```

**File: `math_tools/__init__.py`**
```python
"""
A package of math tools
"""

print("The math_tools package was loaded")

# package version
__version__ = "1.0.0"
```

**File: `math_tools/basic.py`**
```python
"""
Basic math operations
"""

def add(a, b):
    """Addition"""
    return a + b

def subtract(a, b):
    """Subtraction"""
    return a - b

def multiply(a, b):
    """Multiplication"""
    return a * b

def divide(a, b):
    """Division"""
    if b == 0:
        raise ValueError("Division by zero is not possible")
    return a / b
```

**File: `math_tools/advanced.py`**
```python
"""
Advanced math operations
"""

def power(base, exponent):
    """Raising to a power"""
    return base ** exponent

def factorial(n):
    """Factorial"""
    if n < 0:
        raise ValueError("The factorial of a negative number does not exist")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def fibonacci(n):
    """The n-th Fibonacci number"""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
```

### Using the package

```python
# importing whole modules
import math_tools.basic
import math_tools.advanced

result1 = math_tools.basic.add(5, 3)
result2 = math_tools.advanced.factorial(5)

print(f"5 + 3 = {result1}")  # 5 + 3 = 8
print(f"5! = {result2}")     # 5! = 120

# importing specific functions
from math_tools.basic import multiply
from math_tools.advanced import fibonacci

print(f"4 * 7 = {multiply(4, 7)}")  # 4 * 7 = 28
print(f"Fibonacci(10) = {fibonacci(10)}")  # Fibonacci(10) = 55

# importing with an alias
from math_tools import basic as b
from math_tools import advanced as adv

print(b.divide(20, 4))  # 5.0
print(adv.power(2, 10))  # 1024
```

### Using the `__init__.py` file

In `__init__.py` we can define what will be available when the package is imported.

**An improved `__init__.py`:**
```python
"""
math_tools - a package of math operations
"""

__version__ = "1.0.0"
__author__ = "Your Name"

# functions available automatically
from .basic import add, subtract, multiply, divide
from .advanced import power, factorial, fibonacci

# what is available on from math_tools import *
__all__ = ['add', 'subtract', 'multiply', 'divide', 
           'power', 'factorial', 'fibonacci']
```

**Simplified usage:**
```python
import math_tools

# now we can use them directly
print(math_tools.add(3, 4))  # 7
print(math_tools.factorial(6))  # 720
```

---

## Version control system

### Git - what it is and why it matters

**Git** is a distributed version control system that lets us:

- keep track of code changes over time
- have several developers work on a project at the same time
- go back to older versions of the code
- create alternative lines of development (branches)
- record every change and its author

### Git's core concepts

1. **Repository** - the project's main store
2. **Commit** - a saved state of code changes
3. **Branch** - an independent line of development
4. **Merge** - combining two branches
5. **Clone** - making a copy of a repository

### Installing Git

=== "Linux/Ubuntu"
    ```bash
    sudo apt update
    sudo apt install git
    ```

=== "macOS"
    ```bash
    brew install git
    ```

=== "Windows"
    Download it from [git-scm.com](https://git-scm.com) and run the installer.

**Check:**

```bash
git --version
```

### Configuring Git

```bash
# set your name and email
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# view the configuration
git config --list
```

### Basic Git commands

#### 1. Creating a new repository

```bash
# create a directory and move into it
mkdir my_project
cd my_project

# initialize a Git repository
git init
```

#### 2. Adding files and committing

```bash
# create a file
echo "# My project" > README.md

# check the file's status
git status

# add the file to the staging area
git add README.md

# or add all files
git add .

# create a commit
git commit -m "First commit: add README"
```

#### 3. Viewing the history

```bash
# commit history
git log

# short format
git log --oneline

# graphical visualization
git log --graph --oneline --all
```

### A practical example

**Project structure:**
```
my_python_project/
├── .git/
├── README.md
├── main.py
├── utils.py
└── requirements.txt
```

**The Git workflow, step by step:**

```bash
# 1. initialize Git in the project directory
git init

# 2. create a .gitignore file (which files should not be versioned)
echo "__pycache__/" > .gitignore
echo "*.pyc" >> .gitignore
echo ".env" >> .gitignore

# 3. create a README file
echo "# My Python project" > README.md

# 4. create a Python file
cat > main.py << 'EOF'
def main():
    print("Hello, Git!")

if __name__ == "__main__":
    main()
EOF

# 5. add all files
git add .

# 6. the first commit
git commit -m "Initial commit: add main.py and README"

# 7. change main.py
cat > main.py << 'EOF'
def greet(name):
    return f"Hello, {name}!"

def main():
    print(greet("Git"))

if __name__ == "__main__":
    main()
EOF

# 8. view the changes
git diff

# 9. add the changes and commit
git add main.py
git commit -m "Add greet function"

# 10. view the history
git log --oneline
```

### Branches

Branches let us work on different features in parallel.

```bash
# list of branches
git branch

# create a new branch
git branch feature-login

# switch to the branch
git checkout feature-login

# or create and switch in one go
git checkout -b feature-register

# change a file in the new branch
echo "# Login feature" > login.py

# commit in the new branch
git add login.py
git commit -m "Add login feature"

# go back to the main branch
git checkout main

# merge the branch
git merge feature-login

# delete the branch
git branch -d feature-login
```

### Remote repository (GitHub)

```bash
# connect to a repository on GitHub
git remote add origin https://github.com/username/my_project.git

# first push
git push -u origin main

# push changes
git push

# pull changes
git pull
```

---

## Exercises

### Task 1: a simple module
Create a module `geometry.py` containing functions:

- to calculate the area of a triangle
- to calculate the area of a rectangle
- to calculate the area and perimeter of a circle

**Solution:**

**File: `geometry.py`**
```python
"""
A module for geometric shapes
"""

import math

def triangle_area(base, height):
    """Area of a triangle"""
    return 0.5 * base * height

def rectangle_area(length, width):
    """Area of a rectangle"""
    return length * width

def circle_area(radius):
    """Area of a circle"""
    return math.pi * radius ** 2

def circle_perimeter(radius):
    """Perimeter of a circle"""
    return 2 * math.pi * radius
```

**Usage:**
```python
import geometry

print(f"Triangle area: {geometry.triangle_area(10, 5)}")
print(f"Rectangle area: {geometry.rectangle_area(8, 6)}")
print(f"Circle area: {geometry.circle_area(7):.2f}")
print(f"Circle perimeter: {geometry.circle_perimeter(7):.2f}")
```

---

### Task 2: creating a package
Create a package `data_tools` containing:

- `readers.py` - functions for reading data
- `writers.py` - functions for writing data
- `processors.py` - functions for processing data

**Solution:**

**Structure:**
```
data_tools/
├── __init__.py
├── readers.py
├── writers.py
└── processors.py
```

**File: `data_tools/__init__.py`**
```python
"""
A data-processing package
"""

__version__ = "1.0.0"

from .readers import read_file, read_csv
from .writers import write_file, write_csv
from .processors import process_numbers, filter_data

__all__ = ['read_file', 'read_csv', 'write_file', 
           'write_csv', 'process_numbers', 'filter_data']
```

**File: `data_tools/readers.py`**
```python
"""
Functions for reading data
"""

def read_file(filename):
    """Read a text file"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: file '{filename}' was not found"

def read_csv(filename):
    """Read a CSV file"""
    data = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                data.append(line.strip().split(','))
        return data
    except FileNotFoundError:
        return f"Error: file '{filename}' was not found"
```

**File: `data_tools/writers.py`**
```python
"""
Functions for writing data
"""

def write_file(filename, content):
    """Write a text file"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Successfully wrote '{filename}'"
    except Exception as e:
        return f"Error: {e}"

def write_csv(filename, data):
    """Write a CSV file"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            for row in data:
                f.write(','.join(map(str, row)) + '\n')
        return f"Successfully wrote '{filename}'"
    except Exception as e:
        return f"Error: {e}"
```

**File: `data_tools/processors.py`**
```python
"""
Functions for processing data
"""

def process_numbers(numbers):
    """Process a list of numbers"""
    if not numbers:
        return {}
    
    return {
        'sum': sum(numbers),
        'mean': sum(numbers) / len(numbers),
        'minimum': min(numbers),
        'maximum': max(numbers),
        'count': len(numbers)
    }

def filter_data(data, condition):
    """Filter data"""
    return [item for item in data if condition(item)]
```

**Usage:**
```python
from data_tools import write_file, read_file, process_numbers

# write a file
write_file('test.txt', 'Hello, Python!')

# read a file
content = read_file('test.txt')
print(content)

# process numbers
numbers = [10, 25, 30, 45, 50, 15, 20]
stats = process_numbers(numbers)
print(stats)
```

---

### Task 3: working with Git
Create a small Python project and manage it with Git:

1. initialize a Git repository
2. create several Python files
3. create a `.gitignore` file
4. make several commits
5. create a new branch and add new functionality
6. merge the branch into the main branch

**Solution:**

```bash
# 1. create the project directory
mkdir weather_app
cd weather_app

# 2. initialize Git
git init

# 3. create a .gitignore file
cat > .gitignore << 'EOF'
__pycache__/
*.pyc
.env
.vscode/
*.log
EOF

# 4. create a README file
cat > README.md << 'EOF'
# Weather app

A simple Python application for processing weather data.

## Features
- Temperature conversion
- Weather forecast
EOF

# 5. create the main file
cat > weather.py << 'EOF'
"""
Weather app
"""

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def main():
    temp_c = 25
    temp_f = celsius_to_fahrenheit(temp_c)
    print(f"{temp_c}°C = {temp_f}°F")

if __name__ == "__main__":
    main()
EOF

# 6. the first commit
git add .
git commit -m "Initial commit: add core functionality"

# 7. extend the functionality
cat >> weather.py << 'EOF'

def get_weather_description(temp_c):
    """Describe the weather by temperature"""
    if temp_c < 0:
        return "Very cold"
    elif temp_c < 10:
        return "Cold"
    elif temp_c < 20:
        return "Cool"
    elif temp_c < 30:
        return "Warm"
    else:
        return "Hot"
EOF

# 8. the second commit
git add weather.py
git commit -m "Add weather description function"

# 9. create a new branch for the humidity feature
git checkout -b feature-humidity

# 10. add a new function
cat > humidity.py << 'EOF'
"""
Humidity calculations
"""

def calculate_heat_index(temp_c, humidity):
    """Calculate the heat index"""
    temp_f = (temp_c * 9/5) + 32
    
    # a simplified formula
    hi = -42.379 + 2.04901523 * temp_f + 10.14333127 * humidity
    
    return round((hi - 32) * 5/9, 2)  # from Fahrenheit to Celsius

def humidity_status(humidity):
    """Humidity status"""
    if humidity < 30:
        return "Dry"
    elif humidity < 60:
        return "Comfortable"
    else:
        return "Humid"
EOF

# 11. commit in the new branch
git add humidity.py
git commit -m "Add humidity feature"

# 12. go back to the main branch
git checkout main

# 13. merge the branch
git merge feature-humidity

# 14. view the history
git log --oneline --graph --all

# 15. delete the branch
git branch -d feature-humidity
```

---

## Additional resources

### Useful Git commands

```bash
# stash changes temporarily
git stash

# restore the stashed changes
git stash pop

# amend the last commit
git commit --amend

# history of a specific file
git log --follow filename.py

# see who last changed each line of a file
git blame filename.py

# information about remote repositories
git remote -v
```

### Managing Python packages (pip)

```bash
# install a package
pip install package_name

# install a specific version
pip install package_name==1.2.3

# create requirements.txt
pip freeze > requirements.txt

# install from requirements.txt
pip install -r requirements.txt

# uninstall a package
pip uninstall package_name

# list of installed packages
pip list
```

---

## Summary

In this document we covered:

✅ **Modules** - how to create and use your own modules

✅ **import and from** - different ways of importing modules

✅ **Finding modules** - how Python finds modules and how to reload them

✅ **Packages** - how to create and assemble multi-module packages

✅ **Git** - the basics of the version control system and its practical use

These skills are the foundation of professional Python development and teamwork!

be1f2f32d7ad231e <br>
4d56e9fb81edbda6 <br>
db1e38bb0824cdba <br>
61f5555ac130ebab <br>
f577ca0eb349e8a2 <br>
1b1b775211e4ad43 <br>
06c0621276f1fab8 <br>
a94bacfc8f503470 <br>


=== "Linux/macOS"
    ```bash title="Terminal"
    ls -la
    ```

=== "Windows"
    ```powershell title="PowerShell"
    dir
    ```
