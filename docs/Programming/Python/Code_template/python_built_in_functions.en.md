# Python's built-in functions

## Contents
1. [The zip() function](#the_zip_function)
2. [The map() function](#the_map_function)
3. [The filter() function](#the_filter_function)
4. [The reduce() function](#the_reduce_function)
5. [The enumerate() function](#the_enumerate_function)
6. [sorted() and sort()](#sorted_and_sort)
7. [Lambda functions](#lambda_functions)
8. [any() and all()](#any_and_all)
9. [min(), max(), sum()](#min_max_sum)
10. [Practical exercises](#practical_exercises)

---

## The zip() function

`zip()` combines several iterables and returns an iterator of tuples.

### Syntax
```python
zip(*iterables)
```

### Basic examples

#### Example 1: combining two lists

```python
names = ["Giorgi", "Mariam", "Nino"]
ages = [25, 30, 28]

# using zip
result = zip(names, ages)
print(list(result))
# result: [('Giorgi', 25), ('Mariam', 30), ('Nino', 28)]
```

#### Example 2: combining three lists

```python
names = ["Giorgi", "Mariam", "Nino"]
ages = [25, 30, 28]
cities = ["Tbilisi", "Batumi", "Kutaisi"]

for name, age, city in zip(names, ages, cities):
    print(f"{name}, {age} years old, lives in {city}")

# result:
# Giorgi, 25 years old, lives in Tbilisi
# Mariam, 30 years old, lives in Batumi
# Nino, 28 years old, lives in Kutaisi
```

#### Example 3: creating a dict

```python
keys = ["name", "age", "city"]
values = ["Giorgi", 25, "Tbilisi"]

person = dict(zip(keys, values))
print(person)
# result: {'name': 'Giorgi', 'age': 25, 'city': 'Tbilisi'}
```

#### Example 4: lists of different lengths

```python
numbers = [1, 2, 3, 4, 5]
letters = ['a', 'b', 'c']

result = list(zip(numbers, letters))
print(result)
# result: [(1, 'a'), (2, 'b'), (3, 'c')]
# zip stops at the end of the shortest list!
```

#### Example 5: reversing zip (unzip)

```python
pairs = [('Giorgi', 25), ('Mariam', 30), ('Nino', 28)]

names, ages = zip(*pairs)
print(names)  # ('Giorgi', 'Mariam', 'Nino')
print(ages)   # (25, 30, 28)
```

#### Example 6: parallel iteration

```python
temperatures_celsius = [0, 10, 20, 30, 40]
temperatures_fahrenheit = [32, 50, 68, 86, 104]

print("Celsius → Fahrenheit")
for c, f in zip(temperatures_celsius, temperatures_fahrenheit):
    print(f"{c}°C = {f}°F")
```

---

## The map() function

`map()` applies a function to each element of an iterable and returns an iterator of the results.

### Syntax
```python
map(function, iterable, ...)
```

### Basic examples

#### Example 1: squaring numbers

```python
numbers = [1, 2, 3, 4, 5]

def square(x):
    return x ** 2

result = map(square, numbers)
print(list(result))
# result: [1, 4, 9, 16, 25]
```

#### Example 2: with a lambda

```python
numbers = [1, 2, 3, 4, 5]

result = map(lambda x: x ** 2, numbers)
print(list(result))
# result: [1, 4, 9, 16, 25]
```

#### Example 3: transforming strings

```python
words = ["python", "javascript", "ruby"]

result = map(str.upper, words)
print(list(result))
# result: ['PYTHON', 'JAVASCRIPT', 'RUBY']
```

#### Example 4: converting strings to int

```python
string_numbers = ["1", "2", "3", "4", "5"]

result = map(int, string_numbers)
numbers = list(result)
print(numbers)
# result: [1, 2, 3, 4, 5]
print(sum(numbers))  # 15
```

#### Example 5: several lists

```python
list1 = [1, 2, 3, 4]
list2 = [10, 20, 30, 40]

# adding pairs of numbers
result = map(lambda x, y: x + y, list1, list2)
print(list(result))
# result: [11, 22, 33, 44]
```

#### Example 6: a more complex example - temperature conversion

```python
celsius = [0, 10, 20, 30, 40]

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

fahrenheit = list(map(celsius_to_fahrenheit, celsius))
print(fahrenheit)
# result: [32.0, 50.0, 68.0, 86.0, 104.0]
```

#### Example 7: working with dicts

```python
students = [
    {"name": "Giorgi", "grade": 85},
    {"name": "Mariam", "grade": 92},
    {"name": "Nino", "grade": 78}
]

names = list(map(lambda s: s["name"], students))
print(names)
# result: ['Giorgi', 'Mariam', 'Nino']

# raise the grades by 5 points
updated = list(map(lambda s: {**s, "grade": s["grade"] + 5}, students))
print(updated)
```

---

## The filter() function

`filter()` returns an iterator containing only the elements for which the function returns True.

### Syntax
```python
filter(function, iterable)
```

### Basic examples

#### Example 1: filtering odd numbers

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def is_odd(n):
    return n % 2 != 0

odd_numbers = list(filter(is_odd, numbers))
print(odd_numbers)
# result: [1, 3, 5, 7, 9]
```

#### Example 2: with a lambda

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)
# result: [2, 4, 6, 8, 10]
```

#### Example 3: positive numbers

```python
numbers = [-5, -2, 0, 3, 7, -1, 9]

positive = list(filter(lambda x: x > 0, numbers))
print(positive)
# result: [3, 7, 9]
```

#### Example 4: filtering strings

```python
words = ["python", "is", "awesome", "and", "powerful"]

# words longer than 5 characters
long_words = list(filter(lambda w: len(w) > 5, words))
print(long_words)
# result: ['python', 'awesome', 'powerful']
```

#### Example 5: removing None values

```python
values = [1, None, 3, None, 5, 0, 7]

# removing Nones (filter(None, ...) removes every value that counts as False)
filtered = list(filter(None, values))
print(filtered)
# result: [1, 3, 5, 7]
# note: 0 was removed too, because it is falsy!

# a better way to remove only the Nones:
filtered = list(filter(lambda x: x is not None, values))
print(filtered)
# result: [1, 3, 5, 0, 7]
```

#### Example 6: filtering students

```python
students = [
    {"name": "Giorgi", "grade": 85},
    {"name": "Mariam", "grade": 92},
    {"name": "Nino", "grade": 78},
    {"name": "Davit", "grade": 65},
    {"name": "Ana", "grade": 95}
]

# students with a grade of 80 or more
top_students = list(filter(lambda s: s["grade"] >= 80, students))

for student in top_students:
    print(f"{student['name']}: {student['grade']}")

# result:
# Giorgi: 85
# Mariam: 92
# Ana: 95
```

#### Example 7: a complex condition

```python
numbers = list(range(1, 21))

# numbers divisible by 3 or by 5, but not by both
special = list(filter(lambda x: (x % 3 == 0 or x % 5 == 0) and not (x % 3 == 0 and x % 5 == 0), numbers))
print(special)
# result: [3, 5, 6, 9, 10, 12, 18, 20]
```

---

## The reduce() function

`reduce()` applies a function cumulatively to pairs of elements and returns a single value. It must first be imported from `functools`.

### Syntax
```python
from functools import reduce
reduce(function, iterable[, initializer])
```

### Basic examples

#### Example 1: the sum of numbers

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

def add(x, y):
    return x + y

result = reduce(add, numbers)
print(result)  # 15

# i.e.: ((((1 + 2) + 3) + 4) + 5) = 15
```

#### Example 2: with a lambda

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# sum
sum_result = reduce(lambda x, y: x + y, numbers)
print(f"Sum: {sum_result}")  # 15

# product
product = reduce(lambda x, y: x * y, numbers)
print(f"Product: {product}")  # 120
```

#### Example 3: finding the maximum value

```python
from functools import reduce

numbers = [34, 12, 78, 23, 90, 45]

maximum = reduce(lambda x, y: x if x > y else y, numbers)
print(f"Maximum: {maximum}")  # 90
```

#### Example 4: an initial value

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# initial value 10
result = reduce(lambda x, y: x + y, numbers, 10)
print(result)  # 25 (10 + 1 + 2 + 3 + 4 + 5)
```

#### Example 5: joining strings

```python
from functools import reduce

words = ["Python", "is", "a powerful", "language"]

sentence = reduce(lambda x, y: x + " " + y, words)
print(sentence)
# result: Python is a powerful language
```

#### Example 6: a more complex example - factorial

```python
from functools import reduce

def factorial(n):
    return reduce(lambda x, y: x * y, range(1, n + 1))

print(f"5! = {factorial(5)}")   # 120
print(f"7! = {factorial(7)}")   # 5040
```

---

## The enumerate() function

`enumerate()` returns an iterator of (index, value) tuples.

### Syntax
```python
enumerate(iterable, start=0)
```

### Basic examples

#### Example 1: basic usage

```python
fruits = ["apple", "banana", "peach"]

for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# result:
# 0: apple
# 1: banana
# 2: peach
```

#### Example 2: a starting index

```python
fruits = ["apple", "banana", "peach"]

for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# result:
# 1. apple
# 2. banana
# 3. peach
```

#### Example 3: creating a dict

```python
fruits = ["apple", "banana", "peach"]

fruit_dict = dict(enumerate(fruits, start=1))
print(fruit_dict)
# result: {1: 'apple', 2: 'banana', 3: 'peach'}
```

#### Example 4: finding a position

```python
names = ["Giorgi", "Mariam", "Nino", "Davit"]
search_name = "Nino"

for index, name in enumerate(names):
    if name == search_name:
        print(f"{search_name} is at position {index}")
        break
# result: Nino is at position 2
```

#### Example 5: iterating over several lists at once

```python
names = ["Giorgi", "Mariam", "Nino"]
ages = [25, 30, 28]

for i, name in enumerate(names):
    print(f"{i+1}. {name} - {ages[i]} years old")

# result:
# 1. Giorgi - 25 years old
# 2. Mariam - 30 years old
# 3. Nino - 28 years old
```

---

## sorted() and sort()

### sorted() - returns a new sorted list

```python
# basic usage
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
sorted_numbers = sorted(numbers)
print(sorted_numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]
print(numbers)  # [3, 1, 4, 1, 5, 9, 2, 6] - the original is unchanged
```

#### Example 1: descending order

```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
sorted_desc = sorted(numbers, reverse=True)
print(sorted_desc)  # [9, 6, 5, 4, 3, 2, 1, 1]
```

#### Example 2: sorting strings

```python
words = ["python", "javascript", "ruby", "go", "rust"]

# alphabetically
sorted_words = sorted(words)
print(sorted_words)
# result: ['go', 'javascript', 'python', 'ruby', 'rust']

# by length
sorted_by_length = sorted(words, key=len)
print(sorted_by_length)
# result: ['go', 'ruby', 'rust', 'python', 'javascript']
```

#### Example 3: sorting dicts

```python
students = [
    {"name": "Giorgi", "grade": 85},
    {"name": "Mariam", "grade": 92},
    {"name": "Nino", "grade": 78},
    {"name": "Davit", "grade": 95}
]

# by grade
sorted_by_grade = sorted(students, key=lambda s: s["grade"], reverse=True)

for student in sorted_by_grade:
    print(f"{student['name']}: {student['grade']}")

# result:
# Davit: 95
# Mariam: 92
# Giorgi: 85
# Nino: 78
```

#### Example 4: sorting tuples

```python
data = [("Giorgi", 25), ("Mariam", 30), ("Nino", 28)]

# by the first element (the default)
sorted_data = sorted(data)
print(sorted_data)

# by the second element
sorted_by_age = sorted(data, key=lambda x: x[1])
print(sorted_by_age)
# result: [('Giorgi', 25), ('Nino', 28), ('Mariam', 30)]
```

### sort() - sorting the list in place

```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]
# the original changed!
```

---

## Lambda functions

A `lambda` is an anonymous (nameless) function for a single expression.

### Syntax
```python
lambda arguments: expression
```

### Basic examples

#### Example 1: a simple lambda

```python
# an ordinary function
def square(x):
    return x ** 2

# using a lambda
square_lambda = lambda x: x ** 2

print(square(5))         # 25
print(square_lambda(5))  # 25
```

#### Example 2: several arguments

```python
add = lambda x, y: x + y
multiply = lambda x, y: x * y
power = lambda x, y: x ** y

print(add(3, 5))       # 8
print(multiply(3, 5))  # 15
print(power(2, 3))     # 8
```

#### Example 3: a conditional expression

```python
# finding the maximum
max_value = lambda x, y: x if x > y else y
print(max_value(10, 20))  # 20

# odd/even
is_even = lambda x: "even" if x % 2 == 0 else "odd"
print(is_even(7))   # odd
print(is_even(10))  # even
```

#### Example 4: with map

```python
numbers = [1, 2, 3, 4, 5]

# squares
squares = list(map(lambda x: x ** 2, numbers))
print(squares)  # [1, 4, 9, 16, 25]

# doubling
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)  # [2, 4, 6, 8, 10]
```

#### Example 5: with filter

```python
numbers = list(range(1, 11))

# even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4, 6, 8, 10]

# greater than 5
greater = list(filter(lambda x: x > 5, numbers))
print(greater)  # [6, 7, 8, 9, 10]
```

#### Example 6: with sorted

```python
words = ["python", "is", "awesome", "and", "powerful"]

# by length
sorted_words = sorted(words, key=lambda w: len(w))
print(sorted_words)
# result: ['is', 'and', 'python', 'awesome', 'powerful']

# by the last letter
sorted_last = sorted(words, key=lambda w: w[-1])
print(sorted_last)
# result: ['and', 'awesome', 'powerful', 'is', 'python']
```

---

## any() and all()

### any() - True if at least one is True

```python
# basic usage
values = [False, False, True, False]
print(any(values))  # True

# all False
values = [False, False, False]
print(any(values))  # False

# all True
values = [True, True, True]
print(any(values))  # True
```

#### any() examples

```python
# numbers
numbers = [0, 0, 5, 0]
print(any(numbers))  # True (5 is truthy)

# is there a positive number?
numbers = [-5, -2, -3, -1]
print(any(n > 0 for n in numbers))  # False

numbers = [-5, 3, -3, -1]
print(any(n > 0 for n in numbers))  # True

# strings
words = ["python", "java", "ruby"]
print(any(len(w) > 5 for w in words))  # True (python)
```

### all() - True if all are True

```python
# basic usage
values = [True, True, True]
print(all(values))  # True

# one False
values = [True, False, True]
print(all(values))  # False

# all False
values = [False, False, False]
print(all(values))  # False
```

#### all() examples

```python
# are they all positive?
numbers = [1, 2, 3, 4, 5]
print(all(n > 0 for n in numbers))  # True

numbers = [1, 2, -3, 4, 5]
print(all(n > 0 for n in numbers))  # False

# does every word start with "p"?
words = ["python", "programming", "pip"]
print(all(w.startswith("p") for w in words))  # True

# is every number even?
numbers = [2, 4, 6, 8, 10]
print(all(n % 2 == 0 for n in numbers))  # True
```

---

## min(), max(), sum()

### min() - the smallest value

```python
numbers = [34, 12, 78, 23, 90, 45]
print(min(numbers))  # 12

# strings (alphabetically)
words = ["python", "java", "ruby"]
print(min(words))  # 'java'

# the key parameter
words = ["python", "is", "awesome"]
shortest = min(words, key=len)
print(shortest)  # 'is'

# dicts
students = [
    {"name": "Giorgi", "grade": 85},
    {"name": "Nino", "grade": 78},
    {"name": "Mariam", "grade": 92}
]
lowest = min(students, key=lambda s: s["grade"])
print(f"Lowest grade: {lowest['name']} - {lowest['grade']}")
```

### max() - the largest value

```python
numbers = [34, 12, 78, 23, 90, 45]
print(max(numbers))  # 90

# the key parameter
words = ["python", "is", "awesome"]
longest = max(words, key=len)
print(longest)  # 'awesome'

# several arguments
print(max(10, 20, 5, 30, 15))  # 30
```

### sum() - the sum of numbers

```python
numbers = [1, 2, 3, 4, 5]
print(sum(numbers))  # 15

# an initial value
print(sum(numbers, 10))  # 25

# calculating the average
average = sum(numbers) / len(numbers)
print(f"Average: {average}")  # 3.0

# the total of the grades
students = [
    {"name": "Giorgi", "grade": 85},
    {"name": "Mariam", "grade": 92},
    {"name": "Nino", "grade": 78}
]
total = sum(s["grade"] for s in students)
print(f"Total grade: {total}")  # 255
```

---

## Practical exercises

### Task 1: processing student data

Write a program that processes student data.

**Solution:**

```python
students = [
    {"name": "Giorgi", "grades": [85, 90, 78, 92]},
    {"name": "Mariam", "grades": [92, 88, 95, 90]},
    {"name": "Nino", "grades": [78, 82, 75, 80]},
    {"name": "Davit", "grades": [95, 92, 98, 94]}
]

# 1. add the average grades
students_with_avg = list(map(
    lambda s: {**s, "average": sum(s["grades"]) / len(s["grades"])},
    students
))

# 2. sort by average
sorted_students = sorted(students_with_avg, key=lambda s: s["average"], reverse=True)

# 3. only averages of 85 or more
top_students = list(filter(lambda s: s["average"] >= 85, sorted_students))

print("=== Top students (average ≥ 85) ===")
for i, student in enumerate(top_students, 1):
    print(f"{i}. {student['name']}: {student['average']:.2f}")

# result:
# === Top students (average ≥ 85) ===
# 1. Davit: 94.75
# 2. Mariam: 91.25
# 3. Giorgi: 86.25
```

---

### Task 2: analysing temperatures

Process temperature data.

**Solution:**

```python
# temperatures in Celsius (7 days)
temperatures_c = [15, 18, 22, 19, 25, 28, 23]
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# 1. Celsius to Fahrenheit
temperatures_f = list(map(lambda c: (c * 9/5) + 32, temperatures_c))

# 2. pair them with the days
temp_data = list(zip(days, temperatures_c, temperatures_f))

# 3. warm days (>20°C)
warm_days = list(filter(lambda t: t[1] > 20, temp_data))

print("=== All days ===")
for day, c, f in temp_data:
    print(f"{day}: {c}°C = {f:.1f}°F")

print("\n=== Warm days (>20°C) ===")
for day, c, f in warm_days:
    print(f"{day}: {c}°C")

# statistics
print(f"\n=== Statistics ===")
print(f"Average: {sum(temperatures_c) / len(temperatures_c):.1f}°C")
print(f"Minimum: {min(temperatures_c)}°C")
print(f"Maximum: {max(temperatures_c)}°C")
print(f"Warm days: {len(warm_days)} days")
```

---

### Task 3: managing products

Create a product management system.

**Solution:**

```python
products = [
    {"name": "Laptop", "price": 1200, "quantity": 5, "category": "Electronics"},
    {"name": "Mouse", "price": 25, "quantity": 50, "category": "Accessories"},
    {"name": "Keyboard", "price": 75, "quantity": 30, "category": "Accessories"},
    {"name": "Monitor", "price": 300, "quantity": 15, "category": "Electronics"},
    {"name": "Headphones", "price": 50, "quantity": 40, "category": "Accessories"}
]

print("=== 1. Total value ===")
# total value for each product
products_with_total = list(map(
    lambda p: {**p, "total_value": p["price"] * p["quantity"]},
    products
))

for p in products_with_total:
    print(f"{p['name']}: {p['total_value']} GEL")

print("\n=== 2. Expensive products (>100 GEL) ===")
# expensive products
expensive = list(filter(lambda p: p["price"] > 100, products))
for p in expensive:
    print(f"{p['name']}: {p['price']} GEL")

print("\n=== 3. Sorted by price ===")
# sort by price
sorted_by_price = sorted(products, key=lambda p: p["price"], reverse=True)
for i, p in enumerate(sorted_by_price, 1):
    print(f"{i}. {p['name']}: {p['price']} GEL")

print("\n=== 4. Total by category ===")
# total value of the electronics
electronics = filter(lambda p: p["category"] == "Electronics", products)
electronics_value = sum(p["price"] * p["quantity"] for p in electronics)
print(f"Electronics: {electronics_value} GEL")

print("\n=== 5. Stock check ===")
# is the stock of every product sufficient? (>10)
all_stocked = all(p["quantity"] > 10 for p in products)
print(f"Every product has enough stock: {all_stocked}")

# is there any product with stock <10
low_stock = any(p["quantity"] < 10 for p in products)
print(f"There is a low-stock product: {low_stock}")
```

---

### Task 4: analysing words

Analyse a text by various criteria.

**Solution:**

```python
text = """
Python is a powerful programming language that is used
in web development data analysis and artificial intelligence
"""

# 1. split into words and clean up
words = text.lower().split()
words = list(filter(lambda w: len(w) > 2, words))

print(f"=== 1. Basic information ===")
print(f"Number of words: {len(words)}")
print(f"Unique words: {len(set(words))}")

# 2. word lengths
word_lengths = list(map(len, words))
print(f"\n=== 2. Length statistics ===")
print(f"Average length: {sum(word_lengths) / len(word_lengths):.1f}")
print(f"Shortest: {min(word_lengths)}")
print(f"Longest: {max(word_lengths)}")

# 3. long words (>7 characters)
long_words = list(filter(lambda w: len(w) > 7, words))
print(f"\n=== 3. Long words ===")
print(long_words)

# 4. sort by length
sorted_words = sorted(set(words), key=len, reverse=True)
print(f"\n=== 4. The longest words ===")
print(sorted_words[:5])

# 5. word-length pairs
word_length_pairs = list(zip(words, word_lengths))
print(f"\n=== 5. The first 5 pairs ===")
for word, length in word_length_pairs[:5]:
    print(f"{word}: {length} characters")

# 6. are all words >3 characters?
all_long = all(len(w) > 3 for w in words)
print(f"\n=== 6. Checks ===")
print(f"Every word >3 characters: {all_long}")

# is there a word of 10+ characters?
has_very_long = any(len(w) >= 10 for w in words)
print(f"There is a word of 10+ characters: {has_very_long}")
```

---

### Task 5: a complex combination - data analysis

Combine all the functions in one complex task.

**Solution:**

```python
from functools import reduce

# input data
sales_data = [
    {"month": "January", "revenue": 12000, "expenses": 8000},
    {"month": "February", "revenue": 15000, "expenses": 9000},
    {"month": "March", "revenue": 18000, "expenses": 10000},
    {"month": "April", "revenue": 14000, "expenses": 8500},
    {"month": "May", "revenue": 20000, "expenses": 11000}
]

print("=== 1. Adding the profit ===")
# 1. calculate and add the profit
with_profit = list(map(
    lambda d: {**d, "profit": d["revenue"] - d["expenses"]},
    sales_data
))

for data in with_profit:
    print(f"{data['month']}: profit = {data['profit']} GEL")

print("\n=== 2. Profitable months ===")
# 2. only the profitable months (profit > 5000)
profitable = list(filter(lambda d: d["profit"] > 5000, with_profit))
print(f"Number of profitable months: {len(profitable)}")

print("\n=== 3. The best month ===")
# 3. the most profitable month
best_month = max(with_profit, key=lambda d: d["profit"])
print(f"Best: {best_month['month']} - {best_month['profit']} GEL profit")

print("\n=== 4. Totals ===")
# 4. total revenue
total_revenue = reduce(lambda x, y: x + y, map(lambda d: d["revenue"], sales_data))
print(f"Total revenue: {total_revenue} GEL")

# total expenses
total_expenses = sum(d["expenses"] for d in sales_data)
print(f"Total expenses: {total_expenses} GEL")

# total profit
total_profit = sum(d["profit"] for d in with_profit)
print(f"Total profit: {total_profit} GEL")

print("\n=== 5. Averages ===")
# 5. averages
avg_revenue = total_revenue / len(sales_data)
avg_expenses = total_expenses / len(sales_data)
avg_profit = total_profit / len(with_profit)

print(f"Average revenue: {avg_revenue:.2f} GEL")
print(f"Average expenses: {avg_expenses:.2f} GEL")
print(f"Average profit: {avg_profit:.2f} GEL")

print("\n=== 6. Checks ===")
# 6. is every month profitable?
all_profitable = all(d["profit"] > 0 for d in with_profit)
print(f"Every month is profitable: {all_profitable}")

# is there a month with a profit of 10000+?
has_high_profit = any(d["profit"] >= 10000 for d in with_profit)
print(f"There is a month with 10000+ profit: {has_high_profit}")

print("\n=== 7. Detailed report (sorted by profit) ===")
# 7. sort by profit
sorted_data = sorted(with_profit, key=lambda d: d["profit"], reverse=True)

for i, data in enumerate(sorted_data, 1):
    profit_percent = (data["profit"] / data["revenue"]) * 100
    print(f"{i}. {data['month']}: profit {data['profit']} GEL ({profit_percent:.1f}%)")
```

---

## Summary

### The main functions in brief

| Function | Purpose | Example |
|---------|-------------|---------|
| `zip()` | combining several lists | `zip([1,2], ['a','b'])` |
| `map()` | applying a function to every element | `map(lambda x: x*2, [1,2,3])` |
| `filter()` | filtering elements | `filter(lambda x: x>0, [-1,2])` |
| `reduce()` | reducing the elements to a single value | `reduce(lambda x,y: x+y, [1,2,3])` |
| `enumerate()` | index + value | `enumerate(['a','b'], start=1)` |
| `sorted()` | creating a sorted list | `sorted([3,1,2])` |
| `lambda` | an anonymous function | `lambda x: x**2` |
| `any()` | is at least one True? | `any([False, True, False])` |
| `all()` | are all True? | `all([True, True, True])` |
| `min()` | the smallest value | `min([1,2,3])` |
| `max()` | the largest value | `max([1,2,3])` |
| `sum()` | the sum of the elements | `sum([1,2,3])` |

### When to use what?

- **zip()**: when we need to iterate over several lists in parallel
- **map()**: when we need to perform the same operation on every element
- **filter()**: when we need to pick particular elements from a list
- **reduce()**: when we need to reduce a list to a single value (sum, product, etc.)
- **enumerate()**: when we need an element and its index
- **lambda**: when we need a simple, single-use function

---

✅ These functions are Python's power - they make code more concise, simpler and more efficient!
