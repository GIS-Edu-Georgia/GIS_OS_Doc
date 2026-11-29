# Iterators and containers in Python

## Introduction

**Containers** are objects that contain other objects (data). **Iterators** let us access that data one item at a time.

---

## 1. Containers

### What is a container?

A container is an object that stores a collection of data. The main containers in Python are:

- **List** - mutable, ordered
- **Tuple** - immutable, ordered
- **Set** - mutable, unordered, unique elements
- **Dictionary** - key-value pairs

### Examples

```python
# List
fruits = ['apple', 'banana', 'peach', 'grape']
print(fruits[0])  # apple

# Tuple
coordinates = (10, 20)
# coordinates[0] = 15  # error! A tuple is immutable

# Set - unique elements
numbers = {1, 2, 3, 3, 4, 5, 5}
print(numbers)  # {1, 2, 3, 4, 5}

# Dictionary
student = {
    'name': 'Giorgi',
    'age': 20,
    'faculty': 'Informatics'
}
print(student['name'])  # Giorgi
```

### A practical example: a grading system

```python
# students' grades
grades = {
    'mathematics': [85, 90, 78, 92],
    'physics': [88, 76, 95, 89],
    'programming': [95, 98, 91, 94]
}

# calculate the average grade
for subject, scores in grades.items():
    average = sum(scores) / len(scores)
    print(f"{subject}: average {average:.1f}")
```

---

## 2. Iteration

### What is iteration?

Iteration is the process of going through the elements of a container one by one.

### The for loop - basic iteration

```python
# iterating over a list
colors = ['red', 'blue', 'green', 'yellow']

for color in colors:
    print(f"colour: {color}")
```

### enumerate() - iteration with an index

```python
# showing the indices
words = ['hello', 'world', 'Python', 'is great']

for index, word in enumerate(words):
    print(f"{index + 1}. {word}")

# output:
# 1. hello
# 2. world
# 3. Python
# 4. is great
```

### zip() - iterating over several lists in parallel

```python
# combining two lists
names = ['Nino', 'Dato', 'Mariam']
scores = [95, 87, 92]

for name, score in zip(names, scores):
    print(f"{name}: {score} points")
```

---

## 3. Iterators

### What is an iterator?

An iterator is an object that can return its elements one after another.

### iter() and next()

```python
# create an iterator over a list
numbers = [1, 2, 3, 4, 5]
iterator = iter(numbers)

# get the elements one at a time
print(next(iterator))  # 1
print(next(iterator))  # 2
print(next(iterator))  # 3
```

### A practical example: reading a file

```python
# a file object is an iterator over its lines
# (an example - this is how you work with a real file)

# with open('text.txt', 'r', encoding='utf-8') as file:
#     for line in file:
#         print(line.strip())

# simulation:
lines = ['first line', 'second line', 'third line']
for line in lines:
    print(line)
```

---

## 4. range() - a number generator

### Using range()

```python
# from 0 to 5 (5 is not included)
for i in range(5):
    print(i, end=' ')  # 0 1 2 3 4

print()

# from 1 to 10
for i in range(1, 11):
    print(i, end=' ')  # 1 2 3 4 5 6 7 8 9 10

print()

# with a step of 2
for i in range(0, 11, 2):
    print(i, end=' ')  # 0 2 4 6 8 10
```

### A practical example: a multiplication table

```python
# the multiplication table for 7
number = 7

print(f"multiplication table for {number}:")
for i in range(1, 11):
    product = number * i
    print(f"{number} × {i} = {product}")
```

---

## 5. List comprehension - creating a list in one line

### Basic syntax

```python
# the usual way
squares = []
for x in range(10):
    squares.append(x ** 2)

# list comprehension - short and elegant
squares = [x ** 2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

### With a condition (if)

```python
# even numbers only
even_numbers = [x for x in range(20) if x % 2 == 0]
print(even_numbers)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# words that start with 'G'
words = ['Giorgi', 'Mariam', 'Giga', 'Nino', 'Gvanca']
g_words = [word for word in words if word.startswith('G')]
print(g_words)  # ['Giorgi', 'Giga', 'Gvanca']
```

### For dictionaries (dictionary comprehension)

```python
# numbers and their squares
squares_dict = {x: x**2 for x in range(1, 6)}
print(squares_dict)  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

---

## 6. Practical tasks

### Task 1: average temperature

```python
# the week's temperatures
temperatures = [23, 25, 22, 24, 26, 27, 25]
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 
        'Friday', 'Saturday', 'Sunday']

# each day's temperature
for day, temp in zip(days, temperatures):
    print(f"{day}: {temp}°C")

# average temperature
average = sum(temperatures) / len(temperatures)
print(f"\naverage temperature: {average:.1f}°C")

# hot days (above 25°C)
hot_days = [day for day, temp in zip(days, temperatures) if temp > 25]
print(f"hot days: {', '.join(hot_days)}")
```

### Task 2: managing products

```python
# a product catalogue
products = [
    {'name': 'Laptop', 'price': 1200, 'quantity': 5},
    {'name': 'Mouse', 'price': 25, 'quantity': 50},
    {'name': 'Keyboard', 'price': 75, 'quantity': 30},
    {'name': 'Monitor', 'price': 300, 'quantity': 15},
]

# show all products
print("product list:")
print("-" * 50)
for i, prod in enumerate(products, 1):
    print(f"{i}. {prod['name']:15} - {prod['price']:>6}₾ "
          f"(in stock: {prod['quantity']})")

# total value
total = sum(p['price'] * p['quantity'] for p in products)
print(f"\ntotal stock value: {total}₾")

# expensive products (over 100₾)
expensive = [p['name'] for p in products if p['price'] > 100]
print(f"expensive products: {', '.join(expensive)}")
```

### Task 3: student ranking

```python
# students' grades
students = {
    'Giorgi': [85, 90, 88, 92],
    'Mariam': [95, 93, 97, 96],
    'Dato': [78, 82, 80, 85],
    'Nino': [88, 91, 89, 93]
}

# calculate the average scores
averages = {}
for name, scores in students.items():
    avg = sum(scores) / len(scores)
    averages[name] = avg

# sort by average score
sorted_students = sorted(averages.items(), key=lambda x: x[1], reverse=True)

print("student ranking:")
print("=" * 40)
for position, (name, score) in enumerate(sorted_students, 1):
    print(f"{position}. {name:10} - average: {score:.2f}")
```

---

## 7. Exercises for you

### Exercise 1: even and odd
Write a program that splits the numbers from 1 to 50 into two lists: even and odd.

```python
# your code here
even = []
odd = []

for num in range(1, 51):
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print(f"Even: {even}")
print(f"Odd: {odd}")
```

### Exercise 2: a book library
Create a list of books (as dictionaries) where each book has a title, an author and a number of pages. Find:
- the longest book
- the books by a particular author
- the average length of the books

```python
# your code here
books = [
    {'title': 'The Knight in the Panther\'s Skin', 'author': 'Rustaveli', 'pages': 350},
    {'title': 'The Right Hand of the Grand Master', 'author': 'Javakhishvili', 'pages': 520},
    {'title': 'Khaji Baia', 'author': 'Kazbegi', 'pages': 180}
]

# the longest book
longest = max(books, key=lambda b: b['pages'])
print(f"Longest: {longest['title']} - {longest['pages']} pages")

# average length
avg_pages = sum(b['pages'] for b in books) / len(books)
print(f"Average length: {avg_pages:.0f} pages")
```

### Exercise 3: a shopping cart
Create a shopping cart simulation:
- add products to the cart
- calculate the total price
- apply a 10% discount to purchases over 100₾

```python
# your code here
cart = []

cart.append({'name': 'Bread', 'price': 2})
cart.append({'name': 'Milk', 'price': 5})
cart.append({'name': 'Cheese', 'price': 3})

total = sum(item['price'] for item in cart)
print(f"Total: {total}₾")

if total > 100:
    discount = total * 0.1
    final_price = total - discount
    print(f"Discount: {discount}₾")
    print(f"To pay: {final_price}₾")
else:
    print(f"To pay: {total}₾")
```

---

## 8. Useful tips

1. **for vs while**: use `for` when you know how many times the loop should run, and `while` when it depends on a condition.

2. **List comprehension**: use it for simple operations; for complex logic an ordinary `for` loop is easier to understand.

3. **enumerate()**: when you need both the index and the element.

4. **zip()**: for processing several lists in parallel.

5. **break and continue**:
   - `break` - stops the loop
   - `continue` - skips the current iteration

```python
# a break example
for i in range(10):
    if i == 5:
        break
    print(i)  # prints: 0, 1, 2, 3, 4

# a continue example
for i in range(5):
    if i == 2:
        continue
    print(i)  # prints: 0, 1, 3, 4
```

---

## Conclusion

Iterators and containers are core components of Python. Knowing them well helps you:
- work with data effectively
- write more compact and understandable code
- use Python's powerful features

Remember: practice makes perfect! Try different examples and write your own programs. 🚀
