# 📘 Set and Dictionary - Python data structures

## 📑 Contents
1. [Introduction](#introduction)
2. [Set](#set)
3. [Dictionary](#dictionary)
4. [Comparison](#comparison_set_vs_dictionary)
5. [Practical tasks](#practical_tasks)

---

## 🔰 Introduction

In Python, data structures help us store and process information in an organized way. The main types are:

- **list** — e.g. `[1, 2, 3]`
- **tuple** — e.g. `(1, 2, 3)`
- **set** — e.g. `{1, 2, 3}`
- **dictionary** — e.g. `{"name": "Ana"}`

In this guide we look at **Set** and **Dictionary** in detail.

---

## 🔷 Set

### 📌 What is a set?

A **set** is a collection of unique elements - the programming counterpart of a mathematical set.

#### 🔑 Main characteristics:

✅ **Uniqueness** - it does not store duplicate elements  
✅ **Unordered** - the order of the elements does not matter  
✅ **Indexing does not work** - `set[0]` raises an error  
✅ **Mutable** - you can add or remove elements

---

### 🛠️ Creating a set

```python
# a simple set
fruits = {"apple", "banana", "orange"}
numbers = {1, 2, 3, 4, 5}

# an empty set
empty_set = set()  # correct
# empty_set = {}   # ❌ this creates an empty dictionary!

# creating a set from a list (duplicates are removed automatically)
my_list = [1, 2, 2, 3, 3, 3]
unique_numbers = set(my_list)  # {1, 2, 3}
```

---

### ➕ Adding elements

```python
fruits = {"apple", "banana"}

# add one element
fruits.add("mango")
print(fruits)  # {"apple", "banana", "mango"}

# add several elements
fruits.update(["kiwi", "grape"])
print(fruits)  # {"apple", "banana", "mango", "kiwi", "grape"}
```

---

### ➖ Removing elements

```python
fruits = {"apple", "banana", "orange"}

# remove() - raises an error if the element does not exist
fruits.remove("banana")  # ✅ works
# fruits.remove("mango")  # ❌ KeyError!

# discard() - safe, raises no error
fruits.discard("orange")  # ✅ works
fruits.discard("mango")   # ✅ no error

# pop() - take out an arbitrary element
removed = fruits.pop()
print(f"Removed: {removed}")

# clear() - empty it completely
fruits.clear()
print(fruits)  # set()
```

---

### 🔍 Membership checks

```python
fruits = {"apple", "banana", "orange"}

# check whether an element exists
if "apple" in fruits:
    print("apple is in the set")

if "mango" not in fruits:
    print("mango is not in the set")

# size of the set
print(len(fruits))  # 3
```

---

### 🧮 Set operations

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# 1️⃣ union - every element from both sets
union = A | B
# or: union = A.union(B)
print(union)  # {1, 2, 3, 4, 5, 6}

# 2️⃣ intersection - only the shared elements
intersection = A & B
# or: intersection = A.intersection(B)
print(intersection)  # {3, 4}

# 3️⃣ difference - in A but not in B
difference = A - B
# or: difference = A.difference(B)
print(difference)  # {1, 2}

# 4️⃣ symmetric difference - elements that are in only one of them
sym_diff = A ^ B
# or: sym_diff = A.symmetric_difference(B)
print(sym_diff)  # {1, 2, 5, 6}

# 5️⃣ subset
C = {1, 2}
print(C.issubset(A))  # True - C is a subset of A

# 6️⃣ superset
print(A.issuperset(C))  # True - A is a superset of C
```

---

### 💡 Practical uses of sets

```python
# example 1: removing duplicates
emails = ["ana@mail.com", "gio@mail.com", "ana@mail.com", "nika@mail.com"]
unique_emails = list(set(emails))
print(unique_emails)  # the unique elements

# example 2: finding mutual friends
ana_friends = {"Gio", "Nika", "Lika"}
gio_friends = {"Ana", "Nika", "Saba"}
common = ana_friends & gio_friends
print(f"Mutual friends: {common}")  # {'Nika'}

# example 3: filtering out the even numbers
numbers = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
odd_numbers = {x for x in numbers if x % 2 != 0}
print(odd_numbers)  # {1, 3, 5, 7, 9}
```

---

## 🔶 Dictionary

### 📌 What is a dictionary?

A **dictionary** is a collection of **key:value** pairs - like word and definition in a real dictionary.

#### 🔑 Main characteristics:

✅ **Keys are unique** - one key, one value  
✅ **Values can repeat** - different keys can have the same value  
✅ **Keys are immutable** - they must be: string, number, tuple  
✅ **Ordered** (Python 3.7+) - keeps the order of elements

---

### 🛠️ Creating a dictionary

```python
# a simple dictionary
student = {
    "name": "Giorgi",
    "age": 21,
    "faculty": "Computer Science",
    "grade": 95
}

# an empty dictionary
empty_dict = {}
# or: empty_dict = dict()

# with the dict() constructor
person = dict(name="Ana", age=20, city="Tbilisi")

# a dictionary from lists
keys = ["name", "age", "city"]
values = ["Nika", 22, "Batumi"]
info = dict(zip(keys, values))
print(info)  # {'name': 'Nika', 'age': 22, 'city': 'Batumi'}
```

---

### 🔍 Accessing elements

```python
student = {
    "name": "Giorgi",
    "age": 21,
    "faculty": "IT"
}

# access by key (if the key does not exist → error)
print(student["name"])  # "Giorgi"
# print(student["grade"])  # ❌ KeyError!

# the get() method (safe, raises no error)
print(student.get("age"))  # 21
print(student.get("grade"))  # None
print(student.get("grade", 0))  # 0 (a default value)
```

---

### ✏️ Changing and adding elements

```python
student = {"name": "Ana", "age": 20}

# change an existing value
student["age"] = 21
print(student)  # {"name": "Ana", "age": 21}

# add a new key:value
student["grade"] = 97
student["faculty"] = "Engineering"
print(student)
# {"name": "Ana", "age": 21, "grade": 97, "faculty": "Engineering"}

# add several elements at once
student.update({"city": "Tbilisi", "year": 2})
```

---

### ❌ Removing elements

```python
student = {
    "name": "Nika",
    "age": 22,
    "grade": 88,
    "city": "Batumi"
}

# del - remove a key (if it does not exist → error)
del student["city"]

# pop() - remove a key and return its value
grade = student.pop("grade")
print(f"Removed grade: {grade}")

# popitem() - remove and return the last pair
last = student.popitem()
print(f"Last pair: {last}")

# clear() - empty it completely
student.clear()
print(student)  # {}
```

---

### 🔧 Dictionary methods

```python
student = {
    "name": "Lika",
    "age": 20,
    "faculty": "Medicine",
    "grade": 92
}

# 1️⃣ keys() - all keys
keys = student.keys()
print(keys)  # dict_keys(['name', 'age', 'faculty', 'grade'])
print(list(keys))  # converted to a list

# 2️⃣ values() - all values
values = student.values()
print(list(values))  # ['Lika', 20, 'Medicine', 92]

# 3️⃣ items() - all key:value pairs
items = student.items()
for key, value in items:
    print(f"{key}: {value}")

# 4️⃣ copy() - a copy of the dictionary
student_copy = student.copy()

# 5️⃣ setdefault() - creates the key if it does not exist
student.setdefault("city", "Tbilisi")
print(student["city"])  # "Tbilisi"
```

---

### 🔁 Working with dictionaries (loops)

```python
prices = {
    "cow": 50,
    "bear": 100,
    "badger": 30,
    "sheep": 25
}

# iterating over keys
for animal in prices:
    print(animal)

# iterating over key-value pairs
for animal, price in prices.items():
    print(f"{animal}: {price} GEL")

# values only
for price in prices.values():
    print(f"Price: {price}")

# filtering
cheap_animals = {k: v for k, v in prices.items() if v < 40}
print(cheap_animals)  # {'badger': 30, 'sheep': 25}
```

---

### 💡 Practical uses of dictionaries

```python
# example 1: student data
students = [
    {"name": "Ana", "age": 20, "grade": 95},
    {"name": "Gio", "age": 21, "grade": 88},
    {"name": "Nika", "age": 19, "grade": 92}
]

# extract the names
names = [student["name"] for student in students]
print(names)

# average grade
average = sum(s["grade"] for s in students) / len(students)
print(f"Average grade: {average}")

# example 2: managing stock
inventory = {
    "apple": 50,
    "banana": 30,
    "orange": 45
}

# add a product
inventory["kiwi"] = 20

# increase the quantity
inventory["apple"] += 10

# find the smallest quantity
min_product = min(inventory, key=inventory.get)
print(f"Lowest stock: {min_product} ({inventory[min_product]} pcs)")

# example 3: merging two dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict1.update(dict2)
print(dict1)  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# Python 3.9+
combined = dict1 | dict2
```

---

## 🔄 Comparison: Set vs Dictionary

| Characteristic | Set | Dictionary |
|--------------|-----|------------|
| **Structure** | a collection of elements | key:value pairs |
| **Syntax** | `{1, 2, 3}` | `{"a": 1, "b": 2}` |
| **Duplicates** | not allowed | keys no, values yes |
| **Access** | not directly to an element | by key |
| **Ordered** | no | yes (Python 3.7+) |
| **Indexing** | no | no (but by key, yes) |
| **Use** | operations, uniqueness | structured storage of data |
| **Mutable** | yes | yes |

---

## 🧩 Practical tasks

### 📝 Set tasks (1-15)

1. **Create and add**: create a set and add 2 new elements
2. **Remove with remove()**: remove an element with the `remove()` method
3. **Safe removal**: use `discard()` so that no error occurs
4. **Intersection**: find the intersection of two sets
5. **Union**: combine two sets
6. **Difference**: find the difference of two sets
7. **Membership**: check whether an element is in a set
8. **Filtering**: put 10 numbers in a set and remove all the even ones
9. **Symmetric difference**: find the symmetric difference of two sets
10. **Copy**: copy a set with the `copy()` method
11. **Removing duplicates**: make a set from a list to remove duplicates
12. **Subset**: check whether one set is a subset of another
13. **Arbitrary removal**: use `pop()` to take out an element
14. **Clearing**: clear a set with the `clear()` method
15. **Conversion**: list → set (unique) → list

---

### 📝 Dictionary tasks (16-30)

16. **Create**: create a dictionary about a student
17. **Add**: add a new field "grade"
18. **Change**: change the "age" value
19. **Delete**: delete one key:value pair
20. **Keys**: print all the keys
21. **Values**: print all the values
22. **Items**: print all the key:value pairs
23. **Several students**: create dictionaries for 3 students and print only the names
24. **Average price**: record items and prices, and find the average
25. **Stock**: create a warehouse (product→quantity)
26. **Update**: increase a product's quantity
27. **Minimum**: find the smallest value
28. **Keys → list**: convert the keys to a list
29. **Values → list**: convert the values to a list
30. **Merge**: merge two dictionaries with the `update()` method

---

## ✅ Answers

### Set tasks (1-15)

```python
# 1. create and add
s = {1, 2, 3}
s.add(4)
s.add(5)
print(s)  # {1, 2, 3, 4, 5}

# 2. remove with remove()
s = {1, 2, 3, 4, 5}
s.remove(2)
print(s)  # {1, 3, 4, 5}

# 3. safe removal with discard()
s.discard(100)  # no error
s.discard(3)
print(s)

# 4. intersection
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
intersection = A & B  # or A.intersection(B)
print(intersection)  # {3, 4}

# 5. union
union = A | B  # or A.union(B)
print(union)  # {1, 2, 3, 4, 5, 6}

# 6. difference
difference = A - B  # or A.difference(B)
print(difference)  # {1, 2}

# 7. membership
print("x" in s)  # False
print(1 in s)  # True

# 8. removing the even numbers
numbers = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
odd_only = {x for x in numbers if x % 2 != 0}
print(odd_only)  # {1, 3, 5, 7, 9}

# 9. symmetric difference
sym_diff = A ^ B  # or A.symmetric_difference(B)
print(sym_diff)  # {1, 2, 5, 6}

# 10. making a copy
s = {1, 2, 3}
new_s = s.copy()
print(new_s)

# 11. removing duplicates
my_list = [1, 2, 2, 3, 3, 3, 4]
unique = set(my_list)
print(unique)  # {1, 2, 3, 4}

# 12. checking for a subset
A = {1, 2, 3, 4}
B = {1, 2}
print(B.issubset(A))  # True
print(A.issuperset(B))  # True

# 13. pop() - take out an arbitrary element
s = {1, 2, 3, 4}
x = s.pop()
print(f"Removed: {x}")
print(s)

# 14. clearing
s = {1, 2, 3}
s.clear()
print(s)  # set()

# 15. list → set → list
lst = [1, 2, 2, 3, 3, 4]
lst = list(set(lst))
print(lst)  # [1, 2, 3, 4]
```

---

### Dictionary tasks (16-30)

```python
# 16. create a student
student = {"name": "Ana", "age": 20}
print(student)

# 17. add a grade
student["grade"] = 95
print(student)

# 18. change the age
student["age"] = 21
print(student)

# 19. delete a pair
student.pop("grade")
# or: del student["grade"]
print(student)

# 20. all keys
student = {"name": "Gio", "age": 22, "faculty": "IT"}
print(student.keys())  # dict_keys(['name', 'age', 'faculty'])
print(list(student.keys()))  # ['name', 'age', 'faculty']

# 21. all values
print(student.values())
print(list(student.values()))

# 22. all pairs
print(student.items())
for key, value in student.items():
    print(f"{key}: {value}")

# 23. several students - names only
students = [
    {"name": "Gio", "age": 20},
    {"name": "Nika", "age": 22},
    {"name": "Ana", "age": 21}
]
names = [s["name"] for s in students]
print(names)  # ['Gio', 'Nika', 'Ana']

# 24. average price
prices = {"milk": 3, "bread": 2, "cheese": 8}
avg = sum(prices.values()) / len(prices)
print(f"Average price: {avg:.2f}")  # 4.33

# 25. create a warehouse
store = {"apple": 10, "banana": 20}
print(store)

# 26. increase the quantity
store["apple"] += 5
print(store)  # {"apple": 15, "banana": 20}

# 27. the smallest value
min_value = min(store.values())
print(f"Smallest quantity: {min_value}")

# 28. keys → list
keys_list = list(store.keys())
print(keys_list)

# 29. values → list
values_list = list(store.values())
print(values_list)

# 30. merging two dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict1.update(dict2)
print(dict1)  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# or in Python 3.9+:
# combined = dict1 | dict2
```

---

## 🎯 Additional tips

### For sets:
- use them **to remove duplicates** from a list
- ideal for **quickly checking whether an element exists**
- mathematical operations (intersection, union) are very fast

### For dictionaries:
- ideal for **structured data**
- use them **for grouping and counting data**
- `get()` is safe, `[]` is more direct


---

## 📚 Additional resources

- [Python Official Documentation - Sets](https://docs.python.org/3/tutorial/datastructures.html#sets)
- [Python Official Documentation - Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Real Python - Sets Tutorial](https://realpython.com/python-sets/)
- [Real Python - Dictionaries Tutorial](https://realpython.com/python-dicts/)

---

**🚀**
