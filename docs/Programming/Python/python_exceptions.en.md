# Exceptions in Python

## Introduction
An exception is an abnormal or unexpected condition that arises while a program runs and interrupts its normal flow.  
Handling exceptions lets a program **not crash**, but react in a **controlled** way.

---

## The main types of exceptions
Common, frequently encountered errors:
- `SyntaxError` – a syntax error (at the compilation/parsing stage)
- `NameError` – a variable/name does not exist
- `TypeError` – the types are incompatible
- `ValueError` – the value is wrong (the type is right, the value is not)
- `IndexError` – the index is out of range
- `KeyError` – the key does not exist in the dictionary
- `ZeroDivisionError` – division by zero
- `FileNotFoundError` – the file was not found
- `IOError`/`OSError` – problems with input/output operations

```python
# example: ZeroDivisionError
x = 10
y = 0
# print(x / y)  # will raise an error
```

---

## try–except
The basic construct for catching an error:

```python
try:
    risky = int(input("Enter an integer: "))
    print(100 / risky)
except ValueError:
    print("The value entered is not an integer.")
except ZeroDivisionError:
    print("Division by zero is not allowed.")
```

### Catching several types in one clause
```python
try:
    ...
except (ValueError, TypeError) as e:
    print("Could not process:", e)
```

---

## try–except–else–finally
- `else`: runs when **no** exception occurred
- `finally`: runs **always** (important for releasing resources)

```python
try:
    n = int(input("Number: "))
    res = 100 / n
except (ValueError, ZeroDivisionError) as e:
    print("Error:", e)
else:
    print("Success! Result =", res)
finally:
    print("This block always runs (logging / releasing resources).")
```

---

## Raising an error deliberately (`raise`)
```python
def get_even(x):
    if x % 2 != 0:
        raise ValueError("The value must be even.")
    return x

# get_even(3)  # will raise ValueError
```

---

## `with … as` — the context manager
`with` guarantees that a resource is closed/cleaned up automatically (files, network, locks).

```python
# safe file reading
try:
    with open("data.txt", "r", encoding="utf-8") as f:
        for line in f:
            print(line.strip())
except FileNotFoundError:
    print("The file was not found.")
```

The context manager is guaranteed to close the file, even if an error occurs midway.

---

## Custom exception classes
You can define a domain-specific error:

```python
class InvalidGradeError(Exception):
    """Grade outside the valid range."""

def set_grade(value):
    if not (0 <= value <= 100):
        raise InvalidGradeError("The grade must be in the range 0–100.")
    return value
```

---

## Good practices
- Catch **specific** errors; use a broad `except Exception:` only at the top level, for logging.
- Use `finally` to release resources.
- Make the messages **understandable to the user**.
- Do not hide bugs with a `bare except` — you will have a hard time diagnosing the problem.

---

## Anti-patterns (what to avoid)
```python
try:
    dangerous()
except Exception:
    pass   # ❌ silently swallowing every error — bad practice
```

---

## [1] Practical exercises #1–#3

### Exercise #1 — safe division
Write a function `safe_div(a, b)` that returns `a/b`.  
If `b == 0`, return `"Division by zero is not allowed"`.
```python
def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Division by zero is not allowed"

print(safe_div(10, 2))  # 5.0
print(safe_div(10, 0))  # the message
```

### Exercise #2 — safe conversion
Read the user's input and convert it to `int`.  
If it cannot be converted, tell the user and ask again.
```python
def read_int(prompt="Number: "):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter an integer. Try again.")

n = read_int()
print("Received:", n)
```

### Exercise #3 — a file and with–as
Using a context manager, read a file whose name the user enters.  
If the file does not exist, inform the user properly and do not crash the program.
```python
def read_file_interactive():
    name = input("File name: ")
    try:
        with open(name, "r", encoding="utf-8") as f:
            print("--- File contents ---")
            print(f.read())
    except FileNotFoundError:
        print("File not found:", name)

read_file_interactive()
```

---

## Discussion and analysis
- `try–except–else–finally` lets us **separate** the successful flow, error handling and resource cleanup.
- `with–as` reduces the risk of leaks (file/network/lock) and keeps the code cleaner.
- Custom exception classes help with clear error management in domain logic.
- The exercises show that **a program should not crash** because of expected errors — it is better to anticipate them and react correctly.

**A practical tip:** in the labs, practise "fault injection" — deliberately create errors (empty input, a missing file, division by zero) and see whether you catch them correctly.
