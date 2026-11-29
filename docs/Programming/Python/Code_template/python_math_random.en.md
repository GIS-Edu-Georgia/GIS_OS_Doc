# 📘 Built-in functions in Python  

---

## 🔹 What are built-in functions?

Python has many **built-in** functions that are used for everyday tasks  
and do not require loading an extra module.

For example:
```python
x = -10
print(abs(x))  # returns the absolute value of a number → 10

y = 5.8
print(round(y))  # rounds → 6
```

🔹 The main built-in numeric functions

| Function | Description | Example | Result |
|---|---|---|---|
| `abs(x)` | returns the absolute value | `abs(-7)` | `7` |
| `pow(x, y)` | raises x to the power y | `pow(2, 3)` | `8` |
| `round(x, n)` | rounds a number to n decimal places | `round(3.14159, 2)` | `3.14` |
| `max(a, b, c)` | returns the largest value | `max(5, 8, 2)` | `8` |
| `min(a, b, c)` | returns the smallest value | `min(5, 8, 2)` | `2` |
| `sum(list)` | adds up the numbers in a list | `sum([1, 2, 3])` | `6` |

## 🔹 Built-in functions
Built-in functions for working with numeric values, the math module and random numbers

🧮 The math module
If we need more complex mathematical calculations, we use the math module.
This module includes many functions: √, sin, cos, log, π and so on.

```python
import math

print(math.sqrt(16))    # square root → 4.0
print(math.pi)          # pi → 3.141592653589793
print(math.cos(0))      # cos(0) → 1.0
print(math.log(10))     # natural logarithm → 2.302585...

```

## 📦 The main functions of the math module

| Function | Description | Example | Result |
|----------|----------|-----------|---------|
| `math.sqrt(x)` | returns the square root | `import math`<br>`print(math.sqrt(25))` | `5.0` |
| `math.pow(x, y)` | raises `x` to the power `y` | `import math`<br>`print(math.pow(2, 4))` | `16.0` |
| `math.floor(x)` | rounds down (to an integer) | `import math`<br>`print(math.floor(3.9))` | `3` |
| `math.ceil(x)` | rounds up (to an integer) | `import math`<br>`print(math.ceil(3.1))` | `4` |
| `math.pi` | the constant π | `import math`<br>`print(math.pi)` | `3.1415...` |
| `math.e` | the constant e | `import math`<br>`print(math.e)` | `2.7182...` |




🎲 Random numbers (the random module)
If we want to generate random numbers, we use the random module.

```python
import random

print(random.random())       # a random float between 0 and 1
print(random.randint(1, 10)) # a random integer from 1 to 10
print(random.choice([2, 4, 6, 8])) # a random choice from a list

```
📦 A short table: the main functions of the random module

| Function | Description | Example | Result (approximate) |
|----------|----------|-----------|------------------------|
| `random.random()` | returns a random float from 0 to 1. | ```import random print(random.random())``` | 0.7345 |
| `random.randint(a, b)` | returns a random integer in the range `[a, b]` (including `b`). | ```import random print(random.randint(5, 15))``` | 11 |
| `random.choice(list)` | returns a random element from a list. | ```import random print(random.choice(['a', 'b', 'c']))``` | `'b'` |
| `random.uniform(a, b)` | returns a random float in the range `[a, b]`. | ```import random print(random.uniform(1, 5))``` | 3.64 |
| `random.shuffle(list)` | shuffles the elements of a list randomly (changes the original list). | ```import random nums = [1, 2, 3, 4] random.shuffle(nums) print(nums)``` | `[3, 1, 4, 2]` *(random)* |


## 🧩 Practical tasks
🧠 Easy <br>

- Ask the user for a number and print its absolute value.

- Find the largest and smallest of three numbers.

- Round a number entered by the user to two decimal places.

⚙️ Medium
- Calculate the area of a circle: S = π * r^2, where r is entered by the user.

- Write a program that prints a random number from 1 to 100.

- Write a program that prints 5 random numbers in a list.



```python
num = float(input("Enter a number: "))
print("Absolute value:", abs(num))



a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
c = float(input("Enter the third number: "))

print("Largest value:", max(a, b, c))
print("Smallest value:", min(a, b, c))



num = float(input("Enter a decimal number: "))
print("Rounded value:", round(num, 2))

import math

r = float(input("Enter the radius: "))
S = math.pi * r ** 2
print("Circle area:", round(S, 2))


import random

print("Random number:", random.randint(1, 100))

import random

nums = [random.randint(1, 100) for _ in range(5)]
print("List of random numbers:", nums)
```

---

Built-in functions (1-10)

1. Absolute value

```python 
# enter a number and compute abs
num = int(input("Number: "))
print(f"Absolute: {abs(num)}")
```
2. Rounding
```python 
# take 3.14159
pi = 3.14159
print(round(pi, 2))  # 3.14
```
3. The minimum of a list
```python
numbers = [5, 2, 8, 1, 9]
print(min(numbers))  # 1
```
4. The maximum
```python
print(max(3, 7, 2, 9, 1))  # 9
```
5. Power
```python
base = 2
exp = 5
print(pow(base, exp))  # 32
```
6. Negative → positive
```python
num = -15
print(abs(num))  # 15
```
7. Rounding the input
```python
num = float(input("Number: "))
print(round(num))
```
8. The minimum of three numbers
```python
a, b, c = 4, 1, 7
print(min(a, b, c))  # 1
```
9. The midpoint of two numbers
```python
a, b = 3, 7
print((a + b) / 2)  # no rounding needed
```
10. Square
```python
num = 4
print(pow(num, 2))  # 16
```

The math module (11-18) <br>
11. Square root
```python
import math
print(math.sqrt(81))  # 9.0
```
12. Circumference of a circle
```python
import math
r = 5
print(2 * math.pi * r)  # ~31.4
```
13. Rounding up
```python
import math
print(math.ceil(3.1))  # 4
```
14. Rounding down
```python
import math
print(math.floor(3.9))  # 3
```
15. Area
```python
import math
r = 3
print(math.pi * pow(r, 2))  # ~28.27
```
16. The integer part
```python
import math
print(math.floor(5.89))  # 5
```
17. Input + square root
```python
import math
num = int(input("Number: "))
print(math.sqrt(num))
```
18. Pi
```python
import math
print(f"Pi = {math.pi:.2f}")
```
Random numbers (19-25) <br>
19. A die
```python
import random
print(random.randint(1, 6))
```
20. Guess the number
```python
import random
secret = random.randint(1, 10)
guess = int(input("Guess (1-10): "))
if guess == secret:
    print("Correct!")

```
21. 3 numbers
```python
import random
for i in range(3):
    print(random.randint(1, 100))
```
22. Even/odd
```python
import random
num = random.randint(1, 20)
print(f"{num} - {'even' if num % 2 == 0 else 'odd'}")

```
23. A random choice
```python
import random
colors = ["red", "blue", "green"]
print(random.choice(colors))
```
24. A list of 5 numbers
```python
import random
numbers = [random.randint(1, 50) for _ in range(5)]
print(numbers)
```
25. Lottery
```python
import random
lotto = random.randint(1, 49)
print(f"Lottery number: {lotto}")
```
