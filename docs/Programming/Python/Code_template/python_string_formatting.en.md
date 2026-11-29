# 🐍 Python String Formatting  
Formatting strings in Python

String formatting lets us **place data into text flexibly and in an organized way**.  
This makes it easy to print variables, numbers or other kinds of information inside a string.

---

!!! warning
    Within this lecture course, using it is not mandatory!

## 🔹 1. Concatenation
The simplest way is to use the `+` operator.

```python
name = "Giorgi"
age = 25
print("My name is " + name + " and I am " + str(age) + " years old.")
```

🧩 **Result:**
```
My name is Giorgi and I am 25 years old.
```

> ❗Note: for numbers you need `str()`, because data of different types cannot be joined directly.

---

## 🔹 2. %-formatting (old style)
This is an old but still working formatting method.

```python
name = "Giorgi"
age = 25
print("My name is %s and I am %d years old." % (name, age))
```

🧩 **Result:**
```
My name is Giorgi and I am 25 years old.
```

📘 `%s` — a string  
📘 `%d` — an integer  
📘 `%f` — a floating-point number  

---

## 🔹 3. The `str.format()` method
A modern and universal way.

```python
name = "Giorgi"
age = 25
print("My name is {} and I am {} years old.".format(name, age))
```

🧩 **Result:**
```
My name is Giorgi and I am 25 years old.
```

You can also give indices:

```python
print("Name: {0}, Age: {1}".format("Giorgi", 25))
```

or names:

```python
print("Name: {n}, Age: {a}".format(n="Giorgi", a=25))
```

---

## 🔹 4. f-strings — 🏆 the modern way
Since Python 3.6, the best and simplest formatting method.

```python
name = "Giorgi"
age = 25
print(f"My name is {name} and I am {age} years old.")
```

🧩 **Result:**
```
My name is Giorgi and I am 25 years old.
```

👉 We can also do calculations:
```python
x = 10
y = 5
print(f"Sum: {x + y}, Product: {x * y}")
```

---

## 🔹 5. Formatting numbers
In f-strings we can easily control how numbers are displayed:

```python
pi = 3.14159265
print(f"π = {pi:.2f}")   # two decimal places
```
🧩 Result:
```
π = 3.14
```

Aligning numbers to a width:
```python
num = 7
print(f"Number: {num:>5}")   # right-aligned
print(f"Number: {num:<5}")   # left-aligned
print(f"Number: {num:^5}")   # centred
```

---

## 🔹 6. Multi-line formatting
f-strings also work across several lines:

```python
name = "Giorgi"
job = "Developer"
print(f\"\"\"
Hello, {name}!
Your role: {job}.
Welcome aboard!
\"\"\")
```

---

## 🔹 7. Example — a formatted table

```python
data = [
    ("Alice", 24, "Engineer"),
    ("Bob", 30, "Designer"),
    ("Giorgi", 25, "Developer")
]

for name, age, job in data:
    print(f"{name:<10} | {age:^5} | {job:>10}")
```

🧩 Result:
```
Alice      |  24   |   Engineer
Bob        |  30   |    Designer
Giorgi     |  25   |   Developer
```

---

## ✅ Conclusion

| Method | Description | Recommendation |
|:--|:--|:--|
| `+` | simple concatenation | for simple cases |
| `%` | old style | no longer used in new code |
| `.format()` | flexible and safe | fine in every version |
| `f""` | the simplest and fastest | 🔥 use it whenever you can |

---
