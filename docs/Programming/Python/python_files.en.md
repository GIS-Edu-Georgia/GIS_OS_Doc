# Working with files in Python

## Introduction
Working with files is essential in programming for storing and sharing data.  
In Python, the built-in function **open()** is used to work with files.

---

## Opening and closing a file
Opening a file:
```python
file = open("data.txt", "r")   # open the file for reading
# work with the file
file.close()                   # close the file
```

Modes:
- `"r"` – read
- `"w"` – write – replaces the existing content
- `"a"` – append
- `"x"` – create a new file
- `"b"` – binary mode (e.g. images)

---

## Reading data from a file
```python
# read the whole file
with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# read line by line
with open("data.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

---

## Writing data to a file
```python
# create a new file or replace an existing one
with open("output.txt", "w", encoding="utf-8") as f:
    f.write("Hello, Python!\n")

# append text to the file
with open("output.txt", "a", encoding="utf-8") as f:
    f.write("Second line\n")
```

---

## File-handling functions (the os module)
The **os module** is used to manage files and folders.

```python
import os

print(os.getcwd())   # current directory
print(os.listdir())  # list of files

os.rename("old.txt", "new.txt")  # rename a file
os.remove("new.txt")             # delete a file
```

---

## [1] Discussion
- **The `with open()` construct** is safer, because the file is closed automatically.  
- The `"w"` mode rewrites the file from scratch, while `"a"` appends to it.  
- **Specifying the encoding (`encoding`)** is essential for writing and reading non-ASCII text (such as Georgian) correctly.  
- Working with files is especially needed for databases, log files, and the CSV/XML/JSON formats.

**Example output:**  
```
Contents of output.txt:
Hello, Python!
Second line
```
