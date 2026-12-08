
# Topic: lists. Operations on lists, multidimensional lists, the tuple data type

## 1. Introduction — the role of data structures in Python
Python offers several basic data types: numbers, strings and Boolean values.  
For organizing data, however, containers are essential — and the most widely used of them are lists and tuples.

- Lists are one of Python's most important and most frequently used data structures. Lists let us store many values in one variable and work efficiently with collections of data.

- With lists we can: <br>
keep related data together <br>
work with large amounts of information <br>
organize and order data <br>
build more complex data structures <br>


## 2. Lists

### 2.1 Creating a list
```python
numbers = [10, 20, 30]
mixed = [1, "hello", True, 3.14]
empty = []
```

### 2.2 Accessing elements
```python
numbers = [10, 20, 30]
print(numbers[0])
print(numbers[2])
print(numbers[-1])
```

## 3. Basic operations on lists

### 3.1 Adding an element
```python
lst.append(4)
lst.insert(1, "Python")
a.extend(b)
```

### 3.2 Removing an element
```python
lst.remove(2)
lst.pop(1)
del lst[1:3]
```

### 3.3 Sorting lists
```python
nums.sort()
nums.sort(reverse=True)
sorted_list = sorted(nums)
```

## 4. Multidimensional lists
```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

## 5. The tuple data type
```python
t = (10, 20, 30)
print(t[0])
```

## 6. Practical examples

### Example 1 — building a list from user input
```python
names = []
for i in range(3):
    name = input("Enter a name: ")
    names.append(name)
print(names)
```

### Example 2 — max/min/average
```python
nums = [10, 20, 5, 40]
print(max(nums), min(nums), sum(nums)/len(nums))
```

### Example 3 — printing a matrix
```python
for row in matrix:
    print("Row:", row)
```

### 1. Creating a list

#### 1.1 Creating an empty list
```python
# creating an empty list with square brackets
my_list = []

# creating an empty list with the list() function
my_list2 = list()

print(my_list)   # []
print(my_list2)  # []
```

#### 1.2 Creating a list with values
```python
# a list of numbers
numbers = [1, 2, 3, 4, 5]

# a list of strings
fruits = ["apple", "pear", "banana", "peach"]

# a list of mixed types
mixed_list = [1, "text", 3.14, True, None]

# a list inside a list (a nested list)
nested_list = [1, 2, [3, 4, 5], 6]

print(numbers)      # [1, 2, 3, 4, 5]
print(fruits)       # ['apple', 'pear', 'banana', 'peach']
print(mixed_list)   # [1, 'text', 3.14, True, None]
```

#### 1.3 Creating a list with the range() function
```python
# a list of the numbers from 0 to 9
numbers = list(range(10))
print(numbers)  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# a list of the numbers from 1 to 10
numbers2 = list(range(1, 11))
print(numbers2)  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# every second number from 0 to 20
even_numbers = list(range(0, 21, 2))
print(even_numbers)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
```

### 2. Accessing list elements (indexing)
```python
fruits = ["apple", "pear", "banana", "peach", "watermelon"]

# the first element (index 0)
print(fruits[0])   # apple

# the third element (index 2)
print(fruits[2])   # banana

# the last element (negative index)
print(fruits[-1])  # watermelon

# second from the end
print(fruits[-2])  # peach

# length of the list
print(len(fruits))  # 5
```

#### 2.1 Slicing (taking part of a list)
```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# the first 3 elements
print(numbers[0:3])   # [0, 1, 2]

# from index 2 up to index 7
print(numbers[2:7])   # [2, 3, 4, 5, 6]

# from index 5 to the end
print(numbers[5:])    # [5, 6, 7, 8, 9]

# from the start up to index 4
print(numbers[:4])    # [0, 1, 2, 3]

# every second element
print(numbers[::2])   # [0, 2, 4, 6, 8]

# reversing the list
print(numbers[::-1])  # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

### 3. Adding elements

#### 3.1 append() - adding at the end
```python
fruits = ["apple", "pear"]
print("Original list:", fruits)

fruits.append("banana")
print("After append:", fruits)

fruits.append("peach")
print("Another append:", fruits)
# result: ['apple', 'pear', 'banana', 'peach']
```

#### 3.2 insert() - adding at a specific position
```python
fruits = ["apple", "banana", "peach"]
print("Original:", fruits)

# insert at index 1
fruits.insert(1, "pear")
print("After insert:", fruits)
# result: ['apple', 'pear', 'banana', 'peach']

# insert at the beginning
fruits.insert(0, "watermelon")
print("At the beginning:", fruits)
# result: ['watermelon', 'apple', 'pear', 'banana', 'peach']
```

#### 3.3 extend() - adding another list
```python
list1 = [1, 2, 3]
list2 = [4, 5, 6]

print("Original list1:", list1)

list1.extend(list2)
print("After extend:", list1)
# result: [1, 2, 3, 4, 5, 6]

# comparison: append vs extend
list3 = [1, 2, 3]
list4 = [1, 2, 3]

list3.append([4, 5])
list4.extend([4, 5])

print("append:", list3)  # [1, 2, 3, [4, 5]]
print("extend:", list4)  # [1, 2, 3, 4, 5]
```

### 4. Removing elements

#### 4.1 remove() - removing by value
```python
fruits = ["apple", "pear", "banana", "peach", "pear"]

fruits.remove("pear")  # the first "pear" is removed
print(fruits)  # ['apple', 'banana', 'peach', 'pear']

# if the element does not exist, an error is raised
try:
    fruits.remove("grape")
except ValueError:
    print("The element was not found in the list!")
```

#### 4.2 pop() - removing by index and returning the element
```python
numbers = [10, 20, 30, 40, 50]

# remove the last element
last = numbers.pop()
print("Removed:", last)      # 50
print("Remaining list:", numbers)  # [10, 20, 30, 40]

# remove a specific index
second = numbers.pop(1)
print("Removed:", second)     # 20
print("Remaining list:", numbers)  # [10, 30, 40]
```

#### 4.3 del - deleting an element or the list
```python
fruits = ["apple", "pear", "banana", "peach", "watermelon"]

# delete a specific element
del fruits[2]
print(fruits)  # ['apple', 'pear', 'peach', 'watermelon']

# delete several elements (a slice)
del fruits[1:3]
print(fruits)  # ['apple', 'watermelon']

# delete the whole list
del fruits
# print(fruits)  # error: the variable no longer exists
```

#### 4.4 clear() - emptying the list
```python
numbers = [1, 2, 3, 4, 5]
numbers.clear()
print(numbers)  # []
```

### 5. Sorting a list

#### 5.1 sort() - sorting the list (in place)
```python
# sorting numbers
numbers = [5, 2, 8, 1, 9, 3]
numbers.sort()
print("Ascending:", numbers)  # [1, 2, 3, 5, 8, 9]

numbers.sort(reverse=True)
print("Descending:", numbers)  # [9, 8, 5, 3, 2, 1]

# sorting strings
fruits = ["banana", "apple", "pear", "peach"]
fruits.sort()
print("Alphabetically:", fruits)
# ['apple', 'banana', 'peach', 'pear']

# sorting by length
words = ["banana", "apple", "pear", "kiwi"]
words.sort(key=len)
print("By length:", words)  # ['pear', 'kiwi', 'apple', 'banana']
```

#### 5.2 sorted() - creating a new sorted list
```python
numbers = [5, 2, 8, 1, 9, 3]

# the original does not change
sorted_numbers = sorted(numbers)
print("Original:", numbers)       # [5, 2, 8, 1, 9, 3]
print("Sorted:", sorted_numbers)  # [1, 2, 3, 5, 8, 9]

# descending
sorted_desc = sorted(numbers, reverse=True)
print("Descending:", sorted_desc)  # [9, 8, 5, 3, 2, 1]
```

#### 5.3 reverse() - reversing a list
```python
numbers = [1, 2, 3, 4, 5]
numbers.reverse()
print(numbers)  # [5, 4, 3, 2, 1]

# alternative - slicing
numbers2 = [1, 2, 3, 4, 5]
reversed_numbers = numbers2[::-1]
print(reversed_numbers)  # [5, 4, 3, 2, 1]
```

### 6. Searching and counting in a list

#### 6.1 The in operator - checking whether an element exists
```python
fruits = ["apple", "pear", "banana", "peach"]

if "banana" in fruits:
    print("banana is in the list")

if "grape" not in fruits:
    print("grape is not in the list")
```

#### 6.2 index() - finding an element's index
```python
fruits = ["apple", "pear", "banana", "peach", "pear"]

# the index of the first "pear"
position = fruits.index("pear")
print(position)  # 1

# searching within a range
position2 = fruits.index("pear", 2)  # start from index 2
print(position2)  # 4

# if the element does not exist
try:
    position = fruits.index("grape")
except ValueError:
    print("The element was not found!")
```

#### 6.3 count() - number of occurrences
```python
numbers = [1, 2, 3, 2, 4, 2, 5, 2]

count_2 = numbers.count(2)
print("Number of 2s:", count_2)  # 4

count_6 = numbers.count(6)
print("Number of 6s:", count_6)  # 0
```

### 7. Other list operations

#### 7.1 Joining lists
```python
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# with the + operator
combined = list1 + list2
print(combined)  # [1, 2, 3, 4, 5, 6]

# with the * operator (repetition)
repeated = list1 * 3
print(repeated)  # [1, 2, 3, 1, 2, 3, 1, 2, 3]
```

#### 7.2 Copying a list
```python
original = [1, 2, 3, 4, 5]

# wrong - copying the reference
copy1 = original
copy1[0] = 999
print("Original:", original)  # [999, 2, 3, 4, 5] - it changed!

# correct - creating a new list
original = [1, 2, 3, 4, 5]
copy2 = original.copy()
# or copy2 = original[:]
copy2[0] = 999
print("Original:", original)  # [1, 2, 3, 4, 5] - unchanged
print("Copy:", copy2)  # [999, 2, 3, 4, 5]
```

### 8. Multidimensional lists

#### 8.1 A two-dimensional list (matrix)
```python
# a 3x3 matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# accessing elements
print(matrix[0][0])  # 1 (first row, first column)
print(matrix[1][2])  # 6 (second row, third column)
print(matrix[2][1])  # 8 (third row, second column)

# selecting rows
print(matrix[0])     # [1, 2, 3] - the first row
print(matrix[1])     # [4, 5, 6] - the second row
```

#### 8.2 Iterating over a matrix
```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# print every element
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()  # new line

# with indices
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        print(f"matrix[{i}][{j}] = {matrix[i][j]}")
```

#### 8.3 A practical example - students' grades
```python
# students' grades in 3 exams
grades = [
    [85, 90, 88],  # student 1
    [92, 87, 95],  # student 2
    [78, 85, 80]   # student 3
]

# each student's average grade
for i, student_grades in enumerate(grades, 1):
    average = sum(student_grades) / len(student_grades)
    print(f"Student {i}: average = {average:.2f}")

# each exam's average grade
for exam in range(3):
    exam_total = sum(grades[student][exam] for student in range(3))
    average = exam_total / 3
    print(f"Exam {exam + 1}: average = {average:.2f}")
```

### 9. The tuple data type

#### 9.1 Creating a tuple
```python
# creating a tuple with parentheses
coordinates = (10, 20)
print(coordinates)  # (10, 20)

# a tuple without parentheses
point = 5, 15
print(point)  # (5, 15)

# a one-element tuple (the comma is required!)
single = (42,)
print(type(single))  # <class 'tuple'>

wrong = (42)
print(type(wrong))   # <class 'int'> - this is not a tuple!

# an empty tuple
empty = ()
print(empty)  # ()
```

#### 9.2 Properties of a tuple
```python
# a tuple is immutable
coordinates = (10, 20, 30)
print(coordinates[0])  # 10 - reading is allowed

# coordinates[0] = 100  # TypeError - changing it is impossible!

# tuple unpacking
x, y, z = coordinates
print(f"x={x}, y={y}, z={z}")  # x=10, y=20, z=30

# swapping values
a = 5
b = 10
a, b = b, a
print(f"a={a}, b={b}")  # a=10, b=5
```

#### 9.3 Tuple vs list - when to use which
```python
# a list - when the data changes
shopping_list = ["milk", "bread", "eggs"]
shopping_list.append("butter")  # OK

# a tuple - when the data must stay unchanged
coordinates = (40.7128, -74.0060)  # coordinates of New York
# coordinates[0] = 0  # error - must not change!

# a tuple as a dictionary key
locations = {
    (40.7128, -74.0060): "New York",
    (51.5074, -0.1278): "London"
}
print(locations[(40.7128, -74.0060)])  # New York
```

#### 9.4 Tuple methods
```python
numbers = (1, 2, 3, 2, 4, 2, 5)

# count() - number of occurrences
print(numbers.count(2))  # 3

# index() - index of an element
print(numbers.index(4))  # 4

# len() - length
print(len(numbers))  # 7

# min() and max()
print(min(numbers))  # 1
print(max(numbers))  # 5
```

### 10. List comprehension (generating lists)

#### 10.1 Basic syntax
```python
# the traditional way
squares = []
for x in range(1, 11):
    squares.append(x ** 2)
print(squares)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# list comprehension
squares = [x ** 2 for x in range(1, 11)]
print(squares)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

#### 10.2 List comprehension with a condition
```python
# even numbers only
evens = [x for x in range(20) if x % 2 == 0]
print(evens)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# squares of the positive numbers
numbers = [-5, -2, 0, 3, 7, -1, 9]
positive_squares = [x ** 2 for x in numbers if x > 0]
print(positive_squares)  # [9, 49, 81]

# filtering strings
words = ["apple", "pear", "kiwi", "banana", "peach"]
long_words = [word for word in words if len(word) > 4]
print(long_words)  # ['apple', 'banana', 'peach']
```


## Practical tasks
Task 1: calculating the average score
Write a program that:

takes the scores of 5 students
calculates the average score
prints the highest and lowest scores

Task 2: filtering a list
From a given list of numbers:

remove all the negative numbers
sort the remaining numbers in descending order
print the result

Task 3: a list of words
Write a program that:

takes words from the user (stop with: "stop")
stores them in a list
sorts them alphabetically
prints the length of each word

Task 4: finding duplicates
Write a function that:

takes a list of numbers
finds all the duplicates
returns a list of the duplicates (each one once)

Task 5: transposing a matrix
Create a function that:

takes a 3x3 matrix
creates the transposed matrix (rows and columns swapped)
returns the new matrix

Task 6: lottery numbers
Write a program that:

creates a list of 6 random numbers (from 1 to 49)
sorts them in ascending order
checks for duplicates
if there is a duplicate, generates the numbers again

Task 7: student ranking
Write a program that:

stores students' names and scores in a list of tuples
sorts the students by score (descending)
prints the ranking (place, name, score)

Task 8: merging lists
Write a function that:

takes two sorted lists
merges them into one sorted list
does not use the sort() or sorted() functions

---

!!! tip "Tips and best practice"
    Use good names: items, numbers, students - clear and descriptive <br>
    List vs tuple: use a tuple for data that does not change <br>
    List comprehension: more compact for simple operations <br>
    Slicing: an efficient way to get parts of lists <br>
    copy(): always use it to create an independent copy of a list <br>
    The in operator: a quick way to check whether an element exists <br>

---

### Task 1: calculating the average score
```python
scores = []
for i in range(5):
    score = float(input(f"Enter the score of student {i+1}: "))
    scores.append(score)

average = sum(scores) / len(scores)
max_score = max(scores)
min_score = min(scores)

print(f"Average score: {average}")
print(f"Highest score: {max_score}")
print(f"Lowest score: {min_score}")
```

### Task 2: filtering a list
```python
numbers = [10, -5, 23, -8, 0, 15, -3, 7]

positive = [x for x in numbers if x >= 0]
positive.sort(reverse=True)

print(positive)
```

### Task 3: a list of words
```python
words = []
while True:
    word = input("Enter a word (or 'stop' to finish): ")
    if word.lower() == "stop":
        break
    words.append(word)

words.sort()
print("The words and their lengths:")
for w in words:
    print(f"{w} — {len(w)} letters")
```

### Task 4: finding duplicates
```python
def find_duplicates(lst):
    seen = set()
    duplicates = set()
    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return list(duplicates)

# example
numbers = [1, 2, 3, 4, 2, 5, 1, 6, 3]
print(find_duplicates(numbers))  # [1, 2, 3]
```

### Task 5: transposing a matrix
```python
def transpose(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    transposed = [[0 for _ in range(rows)] for _ in range(cols)]
    
    for i in range(rows):
        for j in range(cols):
            transposed[j][i] = matrix[i][j]
    
    return transposed

# example
mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]

print(transpose(mat))
# [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
```

### Task 6: lottery numbers
```python
import random

def generate_lotto():
    while True:
        numbers = random.sample(range(1, 50), 6)  # unique numbers automatically
        numbers.sort()
        return numbers

lotto = generate_lotto()
print("Lottery numbers:", lotto)
```

### Task 7: student ranking
```python
students = [
    ("Ana", 85),
    ("Giorgi", 92),
    ("Mariam", 78),
    ("Luka", 95),
    ("Tekla", 88)
]

# sort by score (descending)
sorted_students = sorted(students, key=lambda x: x[1], reverse=True)

print("Ranking:")
for place, (name, score) in enumerate(sorted_students, 1):
    print(f"{place}. {name} — {score} points")
```

### Task 8: merging lists (merging two sorted lists)
```python
def merge_sorted(list1, list2):
    result = []
    i = j = 0
    
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    
    # add the remaining elements
    result.extend(list1[i:])
    result.extend(list2[j:])
    
    return result

# example
a = [1, 3, 5, 7, 9]
b = [2, 4, 6, 8, 10]
print(merge_sorted(a, b))  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```


## Tasks

Create a list called numbers containing the numbers from 1 to 10 and print its length. <br>
Create a list called colors containing 3 colours, then add a new colour with the append method and print the updated list. <br>
Create a list called animals containing the names of 5 animals, then remove the second element with the pop method and print the remaining list. <br>
Create a list called letters containing the letters 'a' to 'f', then use slicing to take the second to fourth elements and print the result. <br>
Create a multidimensional list called matrix, a 2x3 matrix of numbers (for example, [[1,2,3],[4,5,6]]), then print the first element of the second row. <br>
Create a tuple called coordinates containing two numbers (x, y), then print its first element. <br>
Create a tuple called person containing a name, an age and a city, then use unpacking to assign them to the variables name, age, city and print them. <br>
Create a list called mixed containing numbers and strings, then use the index method to find the position of a particular element and print it. <br>
Create a tuple called days containing the days of the week, then try to change one of its elements and comment out the error (a demonstration of immutability). <br>
Create a multidimensional list called board representing a 3x3 noughts-and-crosses board with 'X' and 'O' symbols, then change one of its elements and print the updated matrix. <br>









Solutions
```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(len(numbers))
```

```python
colors = ['red', 'green', 'blue']
colors.append('yellow')
print(colors)
```

```python
animals = ['dog', 'cat', 'bird', 'fish', 'lion']
animals.pop(1)
print(animals)
```

```python
letters = ['a', 'b', 'c', 'd', 'e', 'f']
sliced = letters[1:4]
print(sliced)
```

```python
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[1][0])
```

```python
coordinates = (10, 20)
print(coordinates[0])
```

```python
person = ('John', 30, 'New York')
name, age, city = person
print(name, age, city)
```

```python
mixed = [1, 'apple', 2, 'banana', 3]
position = mixed.index('banana')
print(position)
```

```python
days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')
# days[0] = 'Sunday'  # this would raise a TypeError, because a tuple is immutable
```

```python
board = [['X', 'O', 'X'], ['O', 'X', 'O'], ['X', 'O', 'X']]
board[1][1] = 'O'
print(board)
```
