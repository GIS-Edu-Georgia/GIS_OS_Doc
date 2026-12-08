# Introduction to the Python language

## Introduction
Python is a high-level, interpreted, general-purpose programming language used in scientific computing as well as web development, data analysis, GIS, artificial intelligence and many other fields.  
Its main advantage is its simple syntax and readable code.

---

## A short history of Python
- **1991** – the Dutch programmer **Guido van Rossum** created the Python language.  
- The name comes from the British comedy show *"Monty Python's Flying Circus"*.  
- The language's main principle: *"code should be simple and easy to understand"*.  
- **Python 2** – spread in the early 2000s, but is now obsolete.  
- **Python 3** – today's standard (released in 2008) and actively developed.  

---

## Relation to other programming languages
- **C and C++** – many Python modules and libraries are written in these languages.  
- **Java** – likewise object-oriented, but Python stands out with a simpler syntax.  
- **JavaScript** – both are popular on the web; Python is used more on the server side, JavaScript in the browser.  
- **R** – compared with this data-analysis language, Python is a more general-purpose tool.  

---

## Python's execution environment
- **It is an interpreted language** – code is translated and executed directly by the interpreter, without prior compilation.  
- The interpreter allows you to **work interactively** (the Python REPL).  
- A program is run from the terminal:
  ```bash
  python script.py
  ```

---

## Python syntax, program structure and comments

### Program structure
A Python program consists of:
1. imports (libraries);
2. definitions of variables and functions;
3. the main code blocks.

### Comments
A comment is text that the interpreter does not execute.  
```python
# This is a single-line comment

"""
This is
a multi-line
comment
"""
```

### Reserved words
Python has reserved words that cannot be used as variable names, for example:
```text
and, as, assert, break, class, continue, def, del,
elif, else, except, False, finally, for, from, global,
if, import, in, is, lambda, None, nonlocal, not, or,
pass, raise, return, True, try, while, with, yield
```

---

## [1] Installing the Python interpreter

### Windows
- Download it from the official site: [https://www.python.org/downloads/](https://www.python.org/downloads/)  
- During installation, tick `Add Python to PATH` ✔️.  

### Linux / MacOS
```bash
sudo apt install python3   # Ubuntu/Debian
brew install python3       # MacOS
```

Check the installation:
```bash
python --version
```

---

## The first simple program
File **hello.py**:
```python
print("Hello, World!")
```

Run it from the terminal:
```bash
python hello.py
```

Output:
```
Hello, World!
```
