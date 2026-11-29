# 🌀 Python — loop statements [1]

## Working with loops

In Python a **loop** is a piece of a program that executes the same code repeatedly, as long as a certain condition holds.  
Loops let us process data, repeat actions and automate work.

---

## 🔹 Types of loops in Python

Python has two main loops:

1. **for loop** — when we know the exact number of repetitions.  
2. **while loop** — when the number of repetitions depends on a condition being met.

---
 
## 🧭 The `range()` function in Python

`range()` is a **built-in Python function** that creates a **sequence of numbers**.  
It is used when we need a loop to run **a set number of times**.

```python
for x in range(2, 10, 2):
    print(x)
```

📘 Result:
```
2  
4  
6  
8
```

➡️ the first argument – the start,  
➡️ the second – the end value (not included),  
➡️ the third – the step.

For example:
```python
for i in range(5):
    print(i)
```

➡️ Result:
```
0
1
2
3
4
```

> 💡 `range(5)` means: start at 0 and stop before you reach 5 (5 is not included in the result).

---

## ⚙️ Syntax

```python
range(start, stop, step)
```

### Arguments:

| Argument | Purpose | Example | Result |
|------------|--------------|-----------|---------|
| `start` | where to start | `range(2, 6)` | 2, 3, 4, 5 |
| `stop` | where to end (not included in the result) | `range(0, 3)` | 0, 1, 2 |
| `step` | by how much to increase | `range(1, 10, 2)` | 1, 3, 5, 7, 9 |

---

## 🔹 1 argument
```python
for i in range(4):
    print(i)
```
➡️ Result:
```
0 1 2 3
```

---

## 🔹 2 arguments
```python
for i in range(2, 6):
    print(i)
```
➡️ Result:
```
2 3 4 5
```

---

## 🔹 3 arguments
```python
for i in range(1, 10, 2):
    print(i)
```
➡️ Result:
```
1 3 5 7 9
```

> `step = 2` means the value increases by 2 at each iteration.

---

## 🔻 A negative step
If you want to count backwards, use a negative step (`-1`):

```python
for i in range(10, 0, -1):
    print(i)
```
➡️ Result:
```
10 9 8 7 6 5 4 3 2 1
```

---

## 🔹 The `range()` object

`range()` **does not create a list**; it creates a **range object**, which keeps only its bounds in memory.

```python
nums = range(5)
print(nums)
```
➡️ Result:
```
range(0, 5)
```

If you want to turn this object into a list:
```python
list(range(5))
```
➡️ Result:
```
[0, 1, 2, 3, 4]
```

---

## 🧩 Using it with a `for` loop

```python
for i in range(1, 6):
    print("Iteration:", i)
```

➡️ Result:
```
Iteration: 1  
Iteration: 2  
Iteration: 3  
Iteration: 4  
Iteration: 5  
```

---

## 🎯 A visual explanation – how `range(start, stop, step)` works

---

```mermaid
flowchart TD
    A([🎯 Start]):::startEnd
    A --> B[[range<br/>start stop step]]:::process
    B --> C[Current = start]:::process
    C --> D{i < stop ?}:::decision
    D -->|Yes| E[📄 Print i]:::io
    E --> F[Current += step]:::process
    F --> D
    D -->|No| G((🏁 End)):::startEnd
    
    classDef startEnd fill:#00A67E,stroke:#006B4E,stroke-width:3px,color:white
    classDef process fill:#E1F5FE,stroke:#0288D1,stroke-width:2px
    classDef decision fill:#FFF3E0,stroke:#FF9800,stroke-width:2px,color:#000
    classDef io fill:#E8F5E9,stroke:#43A047,stroke-width:2px

    

```

---

## 💡 Practical examples

| Task | Code | Result |
|----------|------|--------|
| every number from 0 to 9 | `range(10)` | 0–9 |
| from 5 to 15 | `range(5, 16)` | 5–15 |
| only the even numbers from 2 to 20 | `range(2, 21, 2)` | 2, 4, 6, 8, ... 20 |
| from 10 down to 1 | `range(10, 0, -1)` | 10, 9, ... 1 |

---

## 📘 Summary

|  |  |
|----------|---------|
| `range()` creates a sequence of numbers |
| the `stop` value is **not included** in the result |
| `step` sets the step |
| very memory-efficient |
| often used **with `for` loops** |

---

✳️ **Conclusion:**  
`range()` is one of Python's most useful tools,  
because it lets us easily define **how many times** an action runs in a loop and **at what interval**.








### 🔸 The for loop

```python
for i in range(5):
    print("Iteration:", i)
```

📘 Result:
```
Iteration: 0  
Iteration: 1  
Iteration: 2  
Iteration: 3  
Iteration: 4
```

🧩 `range(5)` creates the sequence of numbers from 0 to 4.

---

## 🔹 Loop control statements

| Statement | Description |
|------------|--------|
| `break`    | stops the loop entirely |
| `continue` | skips the current iteration and moves on to the next |
| `pass`     | does nothing (used as a syntactic placeholder) |

---

### 🔸 A break example

```python
for i in range(10):
    if i == 5:
        break
    print(i)
```

📘 Result:
```
0  
1  
2  
3  
4
```

🧩 The loop stops when `i == 5`.

---

### 🔸 A continue example

```python
for i in range(6):
    if i == 3:
        continue
    print(i)
```

📘 Result:
```
0  
1  
2  
4  
5
```

➡️ When `i == 3`, the block is skipped.

---

```mermaid
flowchart TD
  %% style and formatting
  classDef startEnd fill:#00A67E,stroke:#006B4E,stroke-width:2,color:white,fontWeight:bold;
  classDef process fill:#E1F5FE,stroke:#0288D1,stroke-width:1,color:#000;
  classDef decision fill:#FFF3E0,stroke:#FF9800,stroke-width:1,color:#000,fontWeight:bold;
  classDef io fill:#E8F5E9,stroke:#43A047,stroke-width:1,color:#000;
  classDef continue fill:#FFEBEE,stroke:#E53935,stroke-width:1.5,color:#000,fontWeight:bold;

  A([START]):::startEnd --> B[["create the fruits variable"]]:::process
  B --> C["List → ['apple', 'banana', 'orange', 'mango', 'watermelon']"]:::io
  C --> D[["FOR x in fruits"]]:::process

  D --> E{"Is x == 'banana'?"}:::decision
  E -->|YES| H[["continue → jump to the next iteration"]]:::continue
  E -->|NO| F["print(x)"]:::io
  F --> G{"Loop continues?"}:::decision
  G -->|YES| D
  G -->|NO| M([END]):::startEnd
  H --> D


```


---

### 🔸 A pass example

```python
for i in range(3):
    pass  # a temporarily empty block
print("Loop done!")
```

📘 Result:
```
Loop done!
```

🧩 Used when a block is required by the syntax but we are not writing anything yet.

---
<br>
```mermaid
    flowchart TD
    %% style and formatting
    classDef startEnd fill:#00A67E,stroke:#006B4E,stroke-width:2,color:white,fontWeight:bold;
    classDef process fill:#E1F5FE,stroke:#0288D1,stroke-width:1,color:#000;
    classDef decision fill:#FFF3E0,stroke:#FF9800,stroke-width:1,color:#000,fontWeight:bold;
    classDef io fill:#E8F5E9,stroke:#43A047,stroke-width:1,color:#000;
    classDef break fill:#FFCDD2,stroke:#D32F2F,stroke-width:1.5,color:#000,fontWeight:bold;
    classDef pass fill:#F3E5F5,stroke:#7B1FA2,stroke-width:1.5,color:#000,fontWeight:bold;

    A([START]):::startEnd --> B[["create the fruits variable"]]:::process
    B --> C["List → ['apple', 'banana', 'orange', 'mango', 'watermelon']"]:::io
    C --> D[["FOR x in fruits"]]:::process

    D --> E{"Is x == 'banana'?"}:::decision
    E -->|YES| F[["break → stop the loop"]]:::break
    E -->|NO| G{"Is x == 'orange'?"}:::decision
    G -->|YES| H[["pass → nothing, skip"]]:::pass
    G -->|NO| I["print(x)"]:::io
    
    I --> J{"Loop continues?"}:::decision
    H --> J
    J -->|YES| D
    J -->|NO| K([END]):::startEnd
    F --> K

```
---

<br>


```python
# create the fruits variable
fruits = ['apple', 'banana', 'orange', 'mango', 'watermelon']

# FOR loop
for x in fruits:
    # Is x == 'banana'?
    if x == 'banana':
        print("BREAK: stopping the loop")
        break  # ← stops the loop completely
    # Is x == 'orange'?
    elif x == 'orange':
        print("PASS: nothing, skip")
        pass  # ← nothing happens
    else:
        print(x)  # ← print only for the other fruits

print("END: the loop finished")

```


<br>
### 🔸 The while loop

```python
count = 0
while count < 5:
    print("Count =", count)
    count += 1
```

📘 Result:
```
Count = 0  
Count = 1  
Count = 2  
Count = 3  
Count = 4
```

➡️ The `while` loop repeats the block as long as the condition is **True**.

---

## 🔹 enumerate()

`enumerate()` returns the index and the element at the same time.

```python
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(index, fruit)
```

📘 Result:
```
0 apple  
1 banana  
2 cherry
```

---

## 🔹 Looping over a list (list iteration)

```python
numbers = [10, 20, 30, 40]
for n in numbers:
    print(n * 2)
```

📘 Result:
```
20  
40  
60  
80
```

---

## 🔹 Looping over a string (string iteration)

```python
for letter in "Python":
    print(letter)
```

📘 Result:
```
P  
y  
t  
h  
o  
n
```

---

## 🔹 Looping over a dictionary (dictionary iteration)

```python
student = {"name": "Nino", "age": 21, "grade": "A"}

for key, value in student.items():
    print(key, ":", value)
```

📘 Result:
```
name : Nino  
age : 21  
grade : A
```

---

## 🔹 Nested loops

A loop inside a loop is used for double repetition.

```python
for i in range(3):
    for j in range(2):
        print(f"i={i}, j={j}")
```

📘 Result:
```
i=0, j=0  
i=0, j=1  
i=1, j=0  
i=1, j=1  
i=2, j=0  
i=2, j=1
```

---

## 🔹 Example — combining loops

```python
numbers = [1, 2, 3, 4, 5]
even_sum = 0

for n in numbers:
    if n % 2 == 0:
        even_sum += n

print("Sum of the even numbers:", even_sum)
```

📘 Result:
```
Sum of the even numbers: 6
```

---

## 🔹 A practical while + break example

```python
while True:
    word = input("Enter a word (exit to quit): ")
    if word == "exit":
        break
    print("You entered:", word)
```

📘 The loop continues until the user enters "exit".

---

## 🔹 Summary

| Loop type | Use |
|--------------|------------|
| `for` | when the number of repetitions is known in advance |
| `while` | when repetition depends on a condition |
| `break` | stops the loop |
| `continue` | skips the current repetition |
| `pass` | does nothing (placeholder) |
| `range()` | a sequence of numbers |
| `enumerate()` | index + element |

---

📘 **Tasks:**  

1. The sum of numbers
```python
# the sum of the numbers from 1 to 100
summa = 0
for i in range(1, 101):
    summa += i
print(f"Sum: {summa}")  # 5050
```
2. Even numbers
```python
# the even numbers in 1-50
for i in range(2, 51, 2):
    print(i, end=" ")
```
3. A triangle of stars
```python
# a 5-line triangle
for i in range(1, 6):
    print("*" * i)
```
```text
*
**
***
****
*****
```
4. A table
```python
# the table for 7
for i in range(1, 11):
    print(f"7 × {i} = {7*i}")
```
5. Odd numbers
```python
# the odd numbers from 1 to 30
for i in range(1, 31, 2):
    print(i, end=" ")
```
6. A running total
```python
# print the running total from 1 to 10 at each step
summa = 0
for i in range(1, 11):
    summa += i
    print(f"Sum after {i}: {summa}")
```
7. Repeating a word
```python
# "Hello" 5 times
for i in range(5):
    print("Hello!")
```
8. Numbers in reverse
```python
# from 10 to 1
for i in range(10, 0, -1):
    print(i, end=" ")
```
9. Squares
```python
# the squares of 1-10
for i in range(1, 11):
    print(f"{i}² = {i*i}")
```
10. A triangle of numbers
```python
# a triangle made of numbers
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
```

♾️ WHILE loop tasks
11. Checking the input
```python
# enter numbers until 0 is entered
number = 1
while number != 0:
    number = int(input("Enter a number (0 to quit): "))
print("Quitting!")
```
12. A sum with while
```python
# the sum of 1-10
summa = 0
i = 1
while i <= 10:
    summa += i
    i += 1
print(f"Sum: {summa}")
```
13. Guess the number
```python
import random
number = random.randint(1, 20)
guess = 0
while guess != number:
    guess = int(input("Guess (1-20): "))
print("Correct!")
```
14. The sum of the digits
```python
# e.g.: 123 → 1+2+3 = 6
num = int(input("Enter a number: "))
sum_digits = 0
temp = num
while temp > 0:
    sum_digits += temp % 10
    temp //= 10
print(f"Sum of the digits: {sum_digits}")
```
15. Factorial
```python
# the factorial of n
n = int(input("n: "))
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print(f"{n}! = {fact}")
```
16. Even/odd check
```python
# entering an even number
number = int(input("Enter an even number: "))
while number % 2 != 0:
    print("That is not even!")
    number = int(input("Once more: "))
print("It is even!")
```
17. Odd numbers
```python
# the odd numbers from 1 to 20
i = 1
while i <= 20:
    print(i, end=" ")
    i += 2
```
18. A fixed number of inputs
```python
# entering 3 names
count = 0
while count < 3:
    name = input("Name: ")
    print(f"Hello, {name}!")
    count += 1
```
19. Decreasing numbers
```python
# from 10 to 1
i = 10
while i >= 1:
    print(i, end=" ")
    i -= 1
```
20. Waiting for a negative number
```python
# keep asking until a negative number is entered
number = 0
while number >= 0:
    number = int(input("Enter a negative number: "))
print("It is negative!")
```
🔗 Mixed tasks (FOR + WHILE)
21. A pyramid
```python
height = int(input("Height: "))
for i in range(1, height + 1):
    spaces = " " * (height - i)
    stars = "*" * (2 * i - 1)
    print(spaces + stars)
```
22. The Fibonacci sequence
```python
n = int(input("How many: "))
a, b = 0, 1
i = 0
while i < n:
    print(a, end=" ")
    a, b = b, a + b
    i += 1
```
23. A menu
```python
choice = ""
while choice != "0":
    print("\n1. Sum\n2. Table\n0. Quit")
    choice = input("Choice: ")
    if choice == "1":
        # code for the sum
        pass
    elif choice == "2":
        # code for the table
        pass
```
24. The average value
```python
n = int(input("How many: "))
summa = 0
for i in range(n):
    num = int(input(f"{i+1}: "))
    summa += num
print(f"Average: {summa/n}")
```
25. An inverted triangle
```python
for i in range(5, 0, -1):
    print("*" * i)
```
```text
*****
****
***
**
*
```




---
## Task 1: adding numbers with a condition (with a while loop)

Goal: the program keeps adding numbers as long as the variable current_number is not greater than 10 or less than zero. Use a while loop.


```python

total_sum = 0
current_number = 5 # the starting number
limit = 10

print("The loop continues while the number is in the range 0 to 10 inclusive.")

while current_number >= 0 and current_number <= limit:
    print("--------------------")
    print("Current number: ")
    print(current_number)

    # the running total of the numbers
    total_sum = total_sum + current_number

    # check the condition and change the variable
    if current_number < 3:
        current_number = current_number + 3
        print(" > It was less than 3, we added 3.")
    else:
        current_number = current_number + 5
        print(" > It was 3 or more, we added 5.")

# print the result
print("--------------------")
print("The loop finished because the number left the 0-10 range.")
print("Final number: ")
print(current_number)
print("The sum of all the numbers: ")
print(total_sum)

```


## Task 2: counting odd numbers and control statements in a range (with a for loop)

Goal: in the range 1 to 10: <br>
if the number equals 3, use continue. <br>
as soon as the number reaches 8, use break. <br>
count the odd numbers. <br>



```python

odd_count = 0 # counter for the odd numbers
start = 1
end = 10
break_value = 8
continue_value = 3

print("Processing the numbers from 1 to 10...")

for number in range(start, end + 1):
    print("--------------------")
    print("Current number: ")
    print(number)

    # 2. check for break
    if number == break_value:
        print("Reached 8, the loop stopped (break).")
        break

    # 1. check for continue
    if number == continue_value:
        print("The number equals 3, skipping (continue)...")
        continue # the loop moves on to the next iteration

    # 3. count the odd numbers (condition with the % operator)
    if number % 2 != 0:
        odd_count = odd_count + 1
        print(" > It is odd, the counter increased.")
    else:
        print(" > It is even.")

# print the result
print("--------------------")
print("The program finished.")
print("Final number of odd numbers: ")
print(odd_count)

```



## Task 3: checking and counting the characters of a string

Goal: in the string "Guria2025", use a for loop to count: the number of 'a' characters. <br>
the number of digit characters (use a logical or; text = "Guria2025")


```python

text = "Guria2025"
a_count = 0
digit_count = 0

print("String: ")
print(text)
print("Analysing the characters...")

# a for loop over the characters of the string
for char in text:
    print("--------------------")
    print("Current character: ")
    print(char)

    # 1. check for the 'a' character
    if char == 'a':
        a_count = a_count + 1
        print(" > Found an 'a'.")

    # 2. check for a digit character (with the logical OR operator)
    # we check only a few digits, so that it does not get too long
    if char == '0' or char == '1' or char == '2' or char == '5':
        digit_count = digit_count + 1
        print(" > Found a digit character (0, 1, 2 or 5).")


print("--------------------")
print("The analysis finished.")
print("Total number of 'a' characters: ")
print(a_count)
print("Total number of digit characters: ")
print(digit_count)

```


## Task 4: printing even numbers in reverse (with a for loop)

Goal: print only the even numbers from 20 down to 1, using the step argument of the range() function.


```python
start = 20
stop = 0
step = -2

print("Even numbers from 20 down to 1 (in reverse):")

# range(start, stop, step) - using step
for number in range(start, stop, step):
    print(number)

print("The loop finished.")

```



## Task 5: finding a hidden number (with a while loop and break)

Goal: find and print the first number from 1 to 10 that equals 4. As soon as you find it, stop the loop.

```python
secret_number = 4
current = 1

print("Looking for the hidden number...")

while current <= 10:
    print("--------------------")
    print("Current number: ")
    print(current)

    # condition and break
    if current == secret_number:
        print("The hidden number was found!")
        break # stop the loop

    current = current + 1 # increase the counter

# print the result
print("The program finished.")
print("Number found: ")
print(current)

```


## Task 6: skipping multiples of five (with a for loop and continue)

Goal: print the numbers from 1 to 25. <br>
If a number is a multiple of 5 (divisible by 5 with no remainder), skip printing it using the continue statement.

```python

start = 1
end = 25

print("The numbers from 1 to 25 (except multiples of five):")

for i in range(start, end + 1):
    # condition for continue (divisibility)
    if i % 5 == 0:
        print(" >> The number ")
        print(i)
        print(" is a multiple of 5, skipping (continue).")
        continue

    # if continue did not run, the number is printed
    print("Printed number: ")
    print(i)

print("The loop finished.")

```



## Task 7: multiplying a number up to a limit (with a while loop)

Goal: start with the number 2. <br>
Keep multiplying it by 3 until the result is greater than 50.  <br>
Count how many times the multiplication happened. <br>


```python

number = 2
limit = 50
multiplication_count = 0

print("Multiplying the number up to the limit of 50:")

while number <= limit:
    print("--------------------")
    print("Current number: ")
    print(number)

    number = number * 3
    multiplication_count = multiplication_count + 1

    print(" > The number was multiplied by 3.")

# print the result
print("--------------------")
print("The loop finished.")
print("Final number: ")
print(number)
print("Number of multiplications: ")
print(multiplication_count)

```

## Task 8: a condition on the position in a string

Goal: given the string "Georgia". <br>
Go through all its characters with a for loop. <br>
If the character's index (its position, starting from 0) is even, print it.

```python

word = "Georgia"
length = 7 # we know the length

print("Word: ")
print(word)
print("Characters with an even index:")

# range(length) gives the indices 0, 1, 2, 3, 4, 5, 6
for index in range(length):
    # check whether the index is even or odd
    if index % 2 == 0:
        # access the string by index
        char = word[index]
        print("Index: ")
        print(index)
        print("Character: ")
        print(char)
    else:
        print("Index ")
        print(index)
        print(" is odd, skipping.")

print("The loop finished.")
```

## Task 9: checking two conditions together (the and operator)

Goal: print the numbers from 1 to 30. If a number is divisible by both 3 and 5 with no remainder, print "Bingo" next to it.

```python

start = 1
end = 30

print("Checking the numbers for divisibility by 3 and by 5:")

for num in range(start, end + 1):
    print("--------------------")
    print("Number: ")
    print(num)

    # the logical AND operator
    if num % 3 == 0 and num % 5 == 0:
        print("Bingo")
    elif num % 3 == 0:
        print("Divisible only by 3")
    elif num % 5 == 0:
        print("Divisible only by 5")
    else:
        print("Divisible by neither 3 nor 5")

print("The loop finished.")
```

---

### Simple examples

**A) Listing fruit**
```python
fruits = ['apple', 'banana', 'orange']
for fruit in fruits:
    print(fruit)
```
**Result:**
```
apple
banana
orange
```

**B) The sum of numbers**
```python
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print(f"Sum: {total}")
```
**Result:**
```
Sum: 15
```

### Medium-difficulty examples

**C) A (multiplication) table**
```python
for i in range(1, 6):
    print(f"5 × {i} = {5 * i}")
```
**Result:**
```
5 × 1 = 5
5 × 2 = 10
5 × 3 = 15
5 × 4 = 20
5 × 5 = 25
```

---

## 2. The WHILE loop (for an unknown number of repetitions)

### Simple examples

**A) The sum of the numbers (up to 10)**
```python
total = 0
i = 1
while i <= 10:
    total += i
    i += 1
print(f"Sum: {total}")
```
**Result:**
```
Sum: 55
```

**B) User input**
```python
while True:
    name = input("Your name: ")
    if name:
        print(f"Hello, {name}!")
        break
```

### Medium-difficulty examples

**C) Guess the number**
```python
secret = 7
guess = 0
while guess != secret:
    guess = int(input("Guess the number (1-10): "))
    if guess < secret:
        print("Higher!")
    elif guess > secret:
        print("Lower!")
print("Correct!")
```

**D) Factorial**
```python
n = 5
factorial = 1
i = 1
while i <= n:
    factorial *= i
    i += 1
print(f"{n}! = {factorial}")
```
**Result:**
```
5! = 120
```

---

## 3. Comparison - one task with both loops

**Task:** write down the numbers from 1 to 10

**The FOR version**
```python
numbers = []
for i in range(1, 11):
    numbers.append(i)
print(numbers)
```
**Result:**
```
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

**The WHILE version**
```python
numbers = []
i = 1
while i <= 10:
    numbers.append(i)
    i += 1
print(numbers)
```
**Result:**
```
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

---

## 📊 Summary - when to use which loop?

| Loop type | Example of use |
|------------|-------------------|
| **FOR**    | a known number of repetitions, going through the elements of a list, using `range()` |
| **WHILE**  | an unknown number of repetitions, user input, continuing until a condition is met |

---

## 🎯 A complete program (FOR + WHILE + BREAK + PASS)
```python
# FOR + WHILE + BREAK + PASS
print("=== FOR loop ===")
for fruit in ['apple', 'banana']:
    print(fruit)

print("=== WHILE loop ===")
count = 0
while count < 3:
    if count == 1:
        pass  # skip
    else:
        print(f"Number: {count}")
    if count == 2:
        break  # stop
    count += 1
```
**Result:**
```
=== FOR loop ===
apple
banana

=== WHILE loop ===
Number: 0
Number: 2
```
