# 📚 Python: working with files (File I/O)

Working with files is a fundamental part of programming — it lets us read, write, delete and process files.

## 1. Basic file operations

### 1.1. Opening and closing a file: `open()` and `close()`

Before any operation on a file, it must be opened with the built-in function `open()`, which returns a file object.

Syntax:
```python
file_object = open(filename, mode)
```

Overview:

| Mode | Description | Behaviour |
|---|---:|---|
| `'r'` | read | the default; the file must exist |
| `'w'` | write | creates a new file or erases the existing content |
| `'a'` | append | writes at the end of the file; creates the file if it does not exist |
| `'r+'` | read and write | the file must exist; the position starts at the beginning |
| `'w+'` | write and read | creates the file, or erases the existing content |
| `'a+'` | append and read | reading starts at the beginning, writing at the end |

!!! warning "Attention"
    After the operation is finished, the file must be closed with `close()`, so that resources are released and all changes are saved.

!!! tip "Note"
    You may need encoding="utf-8" if you write or read text in a different Unicode script (such as Georgian).

    
#### Example 1: opening and closing a file
```python
# open the file in write mode
file = open("test_file.txt", "w")
# ... operations ...
file.close()
print("The file 'test_file.txt' was created and closed.")
```

### 1.2. Working safely: the `with` statement

The `with` construct guarantees that the file is closed automatically, even if an exception is raised in the block. It is the recommended way in Python.

#### Example 2: using `with`
```python
with open("safe_file.txt", "w", encoding="utf-8") as f:
    f.write("We will write this text to the file.\n")
# the file was closed automatically
print("The file was closed automatically.")
```

## 2. Writing data to a file

The best methods:
- `write(string)` — writes a string and returns the number of characters written.
- `writelines(list_of_strings)` — writes a list of strings (it does not add `\n` by itself).

#### Example 3: using `write()`
```python
with open("data_write.txt", "w", encoding="utf-8") as f:
    f.write("First line.\n")
    f.write("Second line.\n")
    print("Third line (printed to the file)", file=f)
print("Writing finished.")
```
!!! note
    1. with open("data_write.txt", "w") as f: <br>
    open(...) – opens the file named data_write.txt. <br>
    "w" – means write mode. <br>
    If the file does not exist, it is created; if it exists, its existing content is erased. <br>
    with ... as f – creates a context manager: <br>
    when this block ends, the file is closed automatically. <br>
    You do not need f.close(). <br>
    After this line we have the file object f, which we can write to. <br>

    2. f.write("First line.\n")  <br>
    f.write() writes text to the file. <br>
    "First line.\n" <br>
    "First line." — the text written <br>
    \n — the newline character (Enter). <br>

    3. f.write("Second line.\n") <br>
    Likewise: the second line is written to the file, followed by a newline. <br>

    4. print("Third line (printed to the file)", file=f) <br>
    Normally print() prints to the screen. <br>
    But when we give file=f, it means: <br>
    the printing goes to the file instead of the screen. <br>
    In this case "Third line (printed to the file)" is written to the file as text, and a newline is added automatically too. <br>

    5. print("Writing finished.") <br>
    This print prints the text to the screen, because file=f is not given. <br>
    It has nothing to do with the file. <br>
    🔚 As a result, the file data_write.txt will contain: <br>
    First line. <br>
    Second line. <br>
    Third line (printed to the file) <br>
    while the screen shows: <br>
    Writing finished. <br>
    

#### Example 4: using `writelines()`
```python
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open("data_writelines.txt", "w") as f:
    f.writelines(lines)
print("writelines finished.")
```

#### Example 5: appending (`'a'`)
```python
with open("data_append.txt", "w", encoding="utf-8") as f:
    f.write("This was the initial line.\n")

with open("data_append.txt", "a", encoding="utf-8") as f:
    f.write("This was added later.\n")

print("Appending finished.")
```

## 3. Reading data from a file

The main methods:
- `read(size)` — reads size characters; without size, it reads the whole file. <br>
- `readline()` — reads one line. <br>
- `readlines()` — returns all lines in a list. <br>

#### Example 6: `read()` — the whole content
```python
with open("read_example.txt", "w") as f:
    f.write("First line.\nSecond line.\nThird line.")

with open("read_example.txt", "r") as f:
    content = f.read()
    print("--- The whole file ---\n", content)
```

#### Example 7: `readline()` — one line at a time
```python
with open("read_example.txt", "r") as f:
    first_line = f.readline().strip()
    second_line = f.readline().strip()
    print(f"First line: {first_line}")
    print(f"Second line: {second_line}")
```

#### Example 8: `readlines()` — as a list
```python
with open("read_example.txt", "r") as f:
    lines_list = f.readlines()
    for line in lines_list:
        print(line.strip())
```

### 3.1. Iterating over a file

To process large files efficiently, iterate over the file directly — reading one line at a time.

#### Example 9: iteration
```python
with open("read_example.txt", "r") as f:
    for i, line in enumerate(f):
        print(f"Line {i+1}: {line.strip()}")
```

## 4. Manipulating the file system: `os` and `shutil`

Common functions:

| Module | Function | Description |
|---|---|---|
| os | `os.rename(old, new)` | rename |
| os | `os.remove(path)` | delete a file |
| os | `os.mkdir(path)` | create a directory |
| os.path | `os.path.exists(path)` | whether it exists |
| shutil | `shutil.copy(src, dst)` | copy |
| shutil | `shutil.move(src, dst)` | move / rename |
| shutil | `shutil.rmtree(path)` | delete a directory and its contents |

#### Example 10: renaming
```python
import os

with open("old_name.txt", "w") as f:
    f.write("Hello")

os.rename("old_name.txt", "new_name.txt")
print("The file was renamed to: new_name.txt")
```

#### Example 11: deleting
```python
import os

if os.path.exists("new_name.txt"):
    os.remove("new_name.txt")
    print("The file 'new_name.txt' was deleted.")
else:
    print("The file did not exist.")
```

## 5. Practical tasks 


Create a text file and write your name in it.

Read the contents of the file and print it on the screen.

Write 3 lines, then have the program output each of them separately.

Write a program that counts the lines in a file.

Write a program that counts the characters.

Add text to a file without deleting the existing content.

Write a list to a file with writelines().

Read a file and print only the lines that contain the word "Python".

Check whether a file exists, and only then read it.

Read a file and output only the first 5 characters.


Write a list of numbers to a file, then read it back and compute the sum.

Write 10 numbers to a file; the program must then find the maximum.

Create two files and write their combined content to a third file.

Copy a file with shutil.copy().

Write a program that replaces the word "cat" with the word "dog" in a file.

Read a CSV and print only the age.

Add a new row to a CSV.

Change one value in a JSON file and write it back.

Have the program write 100 random numbers to a file.

Have the program read these numbers and output them sorted.


Starter part I — basic operations (open, write, read, close, with) <br>
1. Create `homework.txt` and write a name in it (`w`) — use `with` and `f.write()`. <br>
2. Read the whole content and print it (`f.read()`). <br>
3. Add a surname on a new line (`a`). <br>
4. Make a list of 5 strings and write it to `list_data.txt` with `writelines()` (mind the `\n`). <br>
5. Read `list_data.txt` with readline() 3 times and print it. <br>
6. Read `list_data.txt` with `readlines()` and print the list (`.strip()`). <br>
7. Create `numbers.txt` and write 1–10, one number per line. <br>
8. Read `numbers.txt` and print only the even numbers (iterating over the file). <br>
9. Write a function `safe_write(filename, content)` that uses `with open(..., 'w')`. <br>
10. Write a function `read_and_print(filename)` — that reports a `FileNotFoundError`. <br>

Reading/writing, data processing <br>
11. Create `scores.txt` (name,score) — 5 records. <br>
12. Read `scores.txt` and compute the average score (`.split(',')`, `int()`). <br>
13. Create `passed.txt` — write only the scores > 70. <br>
14. Write the current time to `log.txt` when the program starts (`datetime.datetime.now()`). <br>
15. Write `replace_text(filename, old_word, new_word)` (with a temporary file, or entirely in memory). <br>
16. Create `settings.ini`, write a config to it (e.g. `username=admin\nmax_attempts=5`) and read it into a dictionary. <br>
17. Program: take strings from the user via input and save them to `user_input.txt` until they enter "finish". <br>
18. Read `user_input.txt` and count the number of lines. <br>
19. Create an empty file `empty.txt`. <br>
20. Check that `f.read()` returns '' (an empty string). <br>

Manipulating the file system (`os`, `shutil`) <br>
21. Create a directory `temp_files` (`os.mkdir()`). <br>
22. Create `temp_files/draft.txt`. <br>
23. Rename `draft.txt` → `final.txt` (`os.rename()`). <br>
24. Check `os.path.exists('temp_files/final.txt')`. <br>
25. Copy `final.txt` as `backup.txt` (`shutil.copy()`). <br>
26. Move `backup.txt` one directory up (`shutil.move()`). <br>
27. Delete `backup.txt` (`os.remove()`). <br>
28. Delete `temp_files/final.txt`. <br>
29. Delete the directory `temp_files` (it must contain no files) — `os.rmdir()`.
30. Create `safe_delete(path)`, which does not crash if the file does not exist (`try/except FileNotFoundError` or `os.path.exists()`). <br>
31. Program: create a directory `logs` (if it does not exist) and 10 files in total, `file_1.txt` to `file_10.txt` (`os.makedirs()` and `for`). <br>
32. Delete the files and directory created in 31 (`shutil.rmtree()`). <br>

## 6. Discussion

- Why is `with open(...)` recommended?
  - `with` creates a context manager whose `__exit__` method is always called after the block and closes the file automatically — it guarantees that resources are released and the data stays intact, even when something fails.

- What are the dangers of the `'w'` (write) mode?
  - `'w'` opens or creates the file and *erases* the existing content — use it with great care; if the content must be kept, use `'a'`, or read it first and then write it back.

- What is the difference between `read()`, `readline()` and `readlines()` in terms of memory use?
  - `read()` and `readlines()` load the whole file into memory (as a string or a list of strings) — inefficient for large files.
  - Iterating over the file, or `readline()`, reads line by line and keeps in memory only the part needed at the moment — the best practice for large data.

---




## Starter exercises

```python 
### 1. create a text file and write your name in it
with open("name.txt", "w") as f:
    f.write("My name")

### 2. read the contents of the file and print it
with open("name.txt", "r") as f:
    print(f.read())

### 3. write 3 lines and print each one separately in the program
with open("lines.txt", "w") as f:
    f.write("Line 1\nLine 2\nLine 3\n")

with open("lines.txt", "r") as f:
    for line in f:
        print(line.strip())

### 4. count the lines in a file
with open("lines.txt", "r") as f:
    count = len(f.readlines())

print(count)

### 5. count the characters in a file
with open("lines.txt", "r") as f:
    text = f.read()

print(len(text))

### 6. append text without deleting the existing content
with open("lines.txt", "a") as f:
    f.write("New line\n")

### 7. write a list to a file with writelines()
data = ["One\n", "Two\n", "Three\n"]

with open("list.txt", "w") as f:
    f.writelines(data)

### 8. print only the lines that contain the word "Python"
with open("list.txt", "r") as f:
    for line in f:
        if "Python" in line:
            print(line.strip())

### 9. check that the file exists and then read it
import os

if os.path.exists("list.txt"):
    with open("list.txt") as f:
        print(f.read())
else:
    print("The file does not exist")

### 10. read only the first 5 characters
with open("list.txt") as f:
    print(f.read(5))

### 11. write a list of numbers to a file and compute the sum
nums = [1,2,3,4,5]

with open("nums.txt","w") as f:
    for n in nums:
        f.write(str(n)+"\n")

with open("nums.txt") as f:
    total = sum(int(line) for line in f)

print(total)

### 12. write 10 numbers and find the maximum
numbers = [3,7,1,9,5,12,4,8,6,2]

with open("numbers.txt","w") as f:
    for n in numbers:
        f.write(str(n)+"\n")

with open("numbers.txt") as f:
    mx = max(int(line) for line in f)

print(mx)

### 13. merge two files into a third
with open("a.txt") as f1, open("b.txt") as f2:
    with open("merged.txt","w") as out:
        out.write(f1.read())
        out.write(f2.read())

### 14. copy a file with shutil.copy()
import shutil
shutil.copy("a.txt", "a_copy.txt")

### 15. replace the word "cat" → "dog"
with open("pets.txt") as f:
    text = f.read()

text = text.replace("cat","dog")

with open("pets.txt","w") as f:
    f.write(text)

### 16. CSV – print only the age
with open("data.csv") as f:
    for line in f:
        name, age = line.strip().split(",")
        print(age)

### 17. CSV – add a new row
with open("data.csv","a") as f:
    f.write("Giorgi,25\n")

### 18. JSON – change one of the values
import json

with open("info.json") as f:
    data = json.load(f)

data["age"] = 30

with open("info.json","w") as f:
    json.dump(data, f, indent=4)

### 19. write 100 random numbers to a file
import random

with open("rand.txt","w") as f:
    for _ in range(100):
        f.write(str(random.randint(1,1000))+"\n")

### 20. read these numbers and output them sorted
with open("rand.txt") as f:
    numbers = [int(x) for x in f]

for n in sorted(numbers):
    print(n)

# starter part I — basic operations
### 1. homework.txt – write a name
with open("homework.txt","w") as f:
    f.write("Name")

### 2. read it and print it
with open("homework.txt") as f:
    print(f.read())

### 3. add a surname
with open("homework.txt","a") as f:
    f.write("\nSurname")

### 4. 5 lines with writelines()
lines = ["a\n","b\n","c\n","d\n","e\n"]

with open("list_data.txt","w") as f:
    f.writelines(lines)

### 5. readline() 3 times
with open("list_data.txt") as f:
    print(f.readline().strip())
    print(f.readline().strip())
    print(f.readline().strip())

### 6. readlines() and strip()
with open("list_data.txt") as f:
    lines = [line.strip() for line in f.readlines()]

print(lines)

### 7. numbers.txt – write 1–10
with open("numbers.txt","w") as f:
    for i in range(1,11):
        f.write(str(i)+"\n")

### 8. print only the even ones
with open("numbers.txt") as f:
    for line in f:
        n = int(line)
        if n % 2 == 0:
            print(n)

### 9. safe_write()
def safe_write(filename, content):
    with open(filename,"w") as f:
        f.write(content)

### 10. read_and_print() – FileNotFoundError
def read_and_print(filename):
    try:
        with open(filename) as f:
            print(f.read())
    except FileNotFoundError:
        print("File not found")

# reading/writing, processing
### 11. scores.txt — 5 records
data = ["Ana,80\n","Luka,60\n","Nika,75\n","Mari,95\n","Giorgi,85\n"]

with open("scores.txt","w") as f:
    f.writelines(data)

### 12. average score
with open("scores.txt") as f:
    scores = [int(line.split(",")[1]) for line in f]

avg = sum(scores) / len(scores)
print(avg)

### 13. write only the scores > 70
with open("scores.txt") as f, open("passed.txt","w") as out:
    for line in f:
        name, score = line.split(",")
        if int(score) > 70:
            out.write(line)

### 14. log.txt – the current time
import datetime

with open("log.txt","a") as f:
    f.write(str(datetime.datetime.now())+"\n")

### 15. replace_text()
def replace_text(filename, old, new):
    with open(filename) as f:
        data = f.read()
    data = data.replace(old, new)
    with open(filename,"w") as f:
        f.write(data)

### 16. settings.ini → dict
with open("settings.ini","w") as f:
    f.write("username=admin\nmax_attempts=5")

config = {}
with open("settings.ini") as f:
    for line in f:
        key, val = line.strip().split("=")
        config[key] = val

### 17. writing user_input.txt – until "finish"
with open("user_input.txt","w") as f:
    while True:
        text = input("→ ")
        if text == "finish":
            break
        f.write(text + "\n")

### 18. user_input.txt – count the lines
with open("user_input.txt") as f:
    print(len(f.readlines()))

### 19. create empty.txt
open("empty.txt","w").close()

### 20. check f.read() == ''
with open("empty.txt") as f:
    print(f.read() == "")

# manipulating the file system — os, shutil
### 21. create temp_files
import os
os.mkdir("temp_files")

### 22. temp_files/draft.txt
with open("temp_files/draft.txt","w") as f:
    f.write("Draft")

### 23. rename draft → final
os.rename("temp_files/draft.txt","temp_files/final.txt")

### 24. does the file exist
import os
print(os.path.exists("temp_files/final.txt"))

### 25. copy to backup.txt
import shutil
shutil.copy("temp_files/final.txt","temp_files/backup.txt")

### 26. move backup.txt up a level
shutil.move("temp_files/backup.txt","backup.txt")

### 27. delete backup.txt
os.remove("backup.txt")

### 28. delete temp_files/final.txt
os.remove("temp_files/final.txt")

### 29. delete the directory temp_files
os.rmdir("temp_files")

### 30. safe_delete(path)
def safe_delete(path):
    import os
    try:
        os.remove(path)
    except FileNotFoundError:
        print("The file does not exist")

### 31. create logs and file_1.txt–file_10.txt
os.makedirs("logs", exist_ok=True)

for i in range(1,11):
    with open(f"logs/file_{i}.txt","w") as f:
        f.write("log")

### 32. delete the logs directory entirely
shutil.rmtree("logs")

```
