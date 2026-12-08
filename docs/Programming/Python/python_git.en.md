# Git demonstration - a calculator project

## Project description
This is a simple Python calculator, created to demonstrate Git's core functionality.

---

## Stages of the Git project

### 1. Initializing the project

```bash
mkdir git_demo
cd git_demo
git init
git config user.name "Kapo"
git config user.email "kapo@example.com"
```

**Result:** an empty Git repository was created

---

### 2. Initial files and the first commit

**Files created:**
- `calculator.py` - a simple calculator (addition, subtraction)
- `README.md` - project description

**The program (version 1):**
```python
"""
A simple calculator
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def main():
    print("=== Calculator ===")
    x = 10
    y = 5
    
    print(f"{x} + {y} = {add(x, y)}")
    print(f"{x} - {y} = {subtract(x, y)}")

if __name__ == "__main__":
    main()
```

**Git commands:**
```bash
git add .
git commit -m "Initial commit: add calculator"
```

**Output:**
```
=== Calculator ===
10 + 5 = 15
10 - 5 = 5
```

**Commit ID:** `376fbc2`

---

### 3. Adding a multiplication function

**Changes:**
- added the `multiply()` function
- updated the `main()` function

**Git diff (changes):**
```diff
+def multiply(a, b):
+    """Multiply two numbers"""
+    return a * b
+
 def main():
     print("=== Calculator ===")
     x = 10
     
     print(f"{x} + {y} = {add(x, y)}")
     print(f"{x} - {y} = {subtract(x, y)}")
+    print(f"{x} × {y} = {multiply(x, y)}")
```

**Git commands:**
```bash
git diff                    # view the changes
git add calculator.py
git commit -m "Add multiplication function"
```

**Output:**
```
=== Calculator ===
10 + 5 = 15
10 - 5 = 5
10 × 5 = 50
```

**Commit ID:** `db763f4`

---

### 4. Adding a division function

**Changes:**
- added the `divide()` function, with error handling
- updated the `main()` function
- updated the `README.md` file

**Git diff (changes):**
```diff
+def divide(a, b):
+    """Divide two numbers"""
+    if b == 0:
+        return "Error: division by zero is not possible!"
+    return a / b
+
 def main():
     print("=== Calculator ===")
     
     print(f"{x} + {y} = {add(x, y)}")
     print(f"{x} - {y} = {subtract(x, y)}")
     print(f"{x} × {y} = {multiply(x, y)}")
+    print(f"{x} ÷ {y} = {divide(x, y)}")
```

**README.md update:**
```diff
 ## Features
 - Addition
 - Subtraction
+- Multiplication
+- Division
```

**Git commands:**
```bash
git status              # check the status
git diff                # view the changes
git add .
git commit -m "Add division function and update README"
```

**Output:**
```
=== Calculator ===
10 + 5 = 15
10 - 5 = 5
10 × 5 = 50
10 ÷ 5 = 2.0
```

**Commit ID:** `c74d79f`

---

## Analysing the Git history

### Commit history

```bash
git log --oneline
```

**Result:**
```
c74d79f Add division function and update README
db763f4 Add multiplication function
376fbc2 Initial commit: add calculator
```

### Graphical view

```bash
git log --graph --oneline --all --decorate
```

**Result:**
```
* c74d79f (HEAD -> master) Add division function and update README
* db763f4 Add multiplication function
* 376fbc2 Initial commit: add calculator
```

---

## Comparing changes

### The difference between the first and the last commit

```bash
git diff 376fbc2 c74d79f
```

**Added:**
- 2 new functions (multiply, divide)
- 2 new print lines
- 2 new lines in the README

**Statistics:**
- total changes: +14 lines
- calculator.py: +10 lines
- README.md: +2 lines

---

## Details of a specific commit

### The first commit (376fbc2)

```bash
git show 376fbc2
```

**Information:**
- Author: Kapo
- Date: Fri Jan 2 15:02:50 2026
- Files: 2 new files
- Lines: +29

---

## Useful Git commands

### Basic commands
```bash
git status              # current status
git add <file>          # add a file
git add .               # add all files
git commit -m "msg"     # commit with a message
git log                 # view the history
git log --oneline       # short history
git diff                # view the changes
```

### Advanced commands
```bash
git show <commit-id>           # view a specific commit
git diff <commit1> <commit2>   # compare commits
git log --graph --all          # graphical history
git blame <file>               # who changed each line of a file
```

---

## Conclusion

This demonstration showed:

✅ Creating a Git repository
✅ Adding and committing files
✅ Tracking changes
✅ Viewing the commit history
✅ Comparing changes
✅ Analysing how the project evolved

**Project overview:**
- total: 3 commits
- files: 2 (calculator.py, README.md)
- functions: 4 (add, subtract, multiply, divide)
- line changes: +38 (-0)

Git lets us:
1. keep track of every change
2. go back to any earlier version
3. find out what changed, when and why
4. work on a project as a team
