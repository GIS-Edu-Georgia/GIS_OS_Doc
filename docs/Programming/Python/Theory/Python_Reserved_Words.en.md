# Python's reserved words

This document is intended for students and describes Python's reserved words: what they mean and how they are used.

---

## What are reserved words?

**Reserved words** (keywords) in Python are predefined words that have a special meaning in the language.  
They are used to define the structure of a program and cannot be used as variable names.

**Example (invalid code):**
```python
class = 10   # an error, because 'class' is a reserved word
```

---

## The list of Python's reserved words (Python 3.10+)

```
False      await      else       import     pass
None       break      except     in         raise
True       class      finally    is         return
and        continue   for        lambda     try
as         def        from       nonlocal   while
assert     del        global     not        with
async      elif       if         or         yield
```

---

## Usage examples

### 1. `if`, `elif`, `else`
Used for conditional constructs.
```python
x = 5
if x > 0:
    print("positive")
elif x < 0:
    print("negative")
else:
    print("zero")
```

### 2. `for` and `while`
Used for loops.
```python
for i in range(3):
    print(i)

count = 0
while count < 3:
    print(count)
    count += 1
```

### 3. `def` and `return`
Defining a function and returning a value.
```python
def square(x):
    return x * x

print(square(4))  # 16
```

### 4. `class`
Defining a class in object-oriented programming.
```python
class Person:
    def __init__(self, name):
        self.name = name

p = Person("Nino")
print(p.name)
```

### 5. `try`, `except`, `finally`
Handling exceptions.
```python
try:
    x = 1 / 0
except ZeroDivisionError:
    print("Division by zero!")
finally:
    print("This always runs")
```

---

## Conclusion

- Reserved words are Python's "fundamental building blocks".  
- They have a special meaning in the language and **cannot be used as variable names**.  
- Using them correctly is essential for a program to work correctly.
