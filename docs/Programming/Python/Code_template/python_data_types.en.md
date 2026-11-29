# Python data types

Below are Python's main data types, each with an explanation, examples and a description of how it is used. Every example is designed so that students can easily understand how these types work in practice.

---

## 1. Numbers

**Description:**  
Used to store mathematical values.

**Subtypes:**
- `int`: integers, e.g. `0`, `100`, `-50`
- `float`: floating-point numbers, e.g. `3.14`, `-0.001`
- `complex`: complex numbers, e.g. `2+3j` (where `j` is the imaginary unit)

**Example:**
```python
# integer (int)
age = 25
print("My age:", age)  # prints: My age: 25

# floating-point number (float)
height = 1.75  # in metres
print("My height:", height, "metres")  # prints: My height: 1.75 metres

# complex number (complex)
complex_num = 3 + 4j
print("Complex number:", complex_num)  # prints: Complex number: (3+4j)
```

**Explanation:**  
- `int` is used for whole numbers (age, quantity)
- `float` — for fractional numbers (height, weight)
- `complex` — rarely, mainly in scientific computing

---

## 2. Strings

**Description:**  
A sequence of text or characters. Written in single (`'`) or double (`"`) quotes.

**Example:**
```python
# creating a string
name = "Anna"
greeting = 'Hello, world!'

# joining strings
full_greeting = greeting + " I am " + name + "!"
print(full_greeting)  # prints: Hello, world! I am Anna!

# string length
print("Length of the name:", len(name))  # prints: Length of the name: 4
```

**Explanation:**  
- Used to store text, names and messages
- Strings are joined with the `+` operator
- The `len()` function counts the length of a string

---

## 3. Lists

**Description:**  
An ordered collection of elements that can be changed. Elements are accessed by index (starting from 0).

**Example:**
```python
# creating a list
fruits = ["apple", "banana", "mango", 42]
print("Fruit:", fruits)  # ['apple', 'banana', 'mango', 42]

# changing an element
fruits[1] = "orange"
print("Changed list:", fruits)  # ['apple', 'orange', 'mango', 42]

# adding an element
fruits.append("grape")
print("Extended list:", fruits)  # ['apple', 'orange', 'mango', 42, 'grape']
```

**Explanation:**  
- Lists are flexible and can contain data of different types
- `append()` adds an element at the end
- An element can be accessed or changed by its index

---

## 4. Tuples

**Description:**  
Similar to a list, but it cannot be changed (immutable). Used when the data must not change.

**Example:**
```python
# creating a tuple
coordinates = (10, 20)
print("Coordinates:", coordinates)  # (10, 20)

# accessing an element
x = coordinates[0]
print("x coordinate:", x)  # 10

# changing it is impossible
# coordinates[0] = 15  # will raise an error!
```

**Explanation:**  
- Useful for data that must not change (e.g. coordinates)
- Faster than lists, but less flexible

---

## 5. Sets

**Description:**  
A collection of unique elements, with no order and no duplicates.

**Example:**
```python
# creating a set
numbers = {1, 2, 2, 3, 4}
print("Set:", numbers)  # {1, 2, 3, 4}

# adding an element
numbers.add(5)
print("Extended set:", numbers)  # {1, 2, 3, 4, 5}

# union
other_numbers = {4, 5, 6}
union = numbers.union(other_numbers)
print("Union:", union)  # {1, 2, 3, 4, 5, 6}
```

**Explanation:**  
- Used only for unique values
- `add()` adds an element
- `union()` combines two sets
- Has no indices

---

## 6. Dictionaries

**Description:**  
Stores data as "key–value" pairs. Keys are unique.

**Example:**
```python
# creating a dictionary
student = {"name": "Giorgi", "age": 20, "grade": 95}
print("Student:", student)  # {'name': 'Giorgi', 'age': 20, 'grade': 95}

# accessing a value
print("Name:", student["name"])  # Giorgi

# changing a value
student["age"] = 21
print("Updated age:", student)  # {'name': 'Giorgi', 'age': 21, 'grade': 95}
```

**Explanation:**  
- Ideal for fast lookups by key
- A key can be a string, a number or another immutable type
- A value can be of any type

---

## 7. Boolean

**Description:**  
Logical values: `True` or `False`. Used to check conditions.

**Example:**
```python
# using Booleans
is_student = True
has_car = False

# checking a condition
if is_student:
    print("This person is a student")
if not has_car:
    print("Has no car")
```

**Explanation:**  
- `True` and `False` are used in logical decisions (if-else)
- Often used with comparison operators (`==`, `>`, `<`)

---

## 8. None

**Description:**  
Denotes an empty or undefined value.

**Example:**
```python
# using None
result = None
print("Result:", result)  # None

# checking for None
if result is None:
    print("We have no result yet!")
```

**Explanation:**  
- Used when a variable does not have a value yet
- Often used in functions that do not return a value

---
