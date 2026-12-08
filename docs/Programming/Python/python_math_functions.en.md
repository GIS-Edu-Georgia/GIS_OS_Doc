# Built-in functions and mathematical operations

## Built-in functions in Python
Python has many **built-in functions** that can be used directly, without extra libraries.  
When working with numbers, these are used often:

```python
x = -7
print(abs(x))     # absolute value → 7
print(pow(2, 3))  # power (2^3 = 8)
print(round(3.14159, 2))  # rounding → 3.14
print(max(10, 20, 5))     # maximum → 20
print(min(10, 20, 5))     # minimum → 5
```

---

## Working with numeric values
Numbers can also be converted between types:

```python
print(int("15"))     # from a string to an integer
print(float("3.14")) # from a string to a float
print(str(100))      # from a number to a string
```

---

## The `math` module and mathematical functions
For more advanced mathematical functions, the **math module** is used:

```python
import math

print(math.sqrt(16))     # square root → 4.0
print(math.factorial(5)) # factorial → 120
print(math.ceil(3.2))    # round up → 4
print(math.floor(3.8))   # round down → 3
print(math.pi)           # the value of π
print(math.e)            # Euler's number
```

---

## Random numbers
To generate random numbers, the **random module** is used:

```python
import random

print(random.randint(1, 10))   # an integer in [1, 10]
print(random.random())         # a random float in [0,1)
print(random.choice([2, 4, 6, 8])) # a random element from a list
```

---

## [1] Practical exercise #3

**Task:**  
Write a program that:
1. gets a number from the user;  
2. prints its absolute value;  
3. prints its square root (if it is non-negative);  
4. prints a random number from 1 to the entered number.

**Code:**
```python
import math
import random

n = int(input("Enter a number: "))

print("Absolute value =", abs(n))

if n >= 0:
    print("Square root =", math.sqrt(n))
else:
    print("The square root of a negative number cannot be computed.")

print("Random number [1–n] =", random.randint(1, abs(n)))
```

---

## Discussion and analysis
- We used the built-in function `abs()` for the absolute value.  
- We used `math.sqrt()` for the square root.  
- We used `random.randint()` for a random integer.  
- The program works with both positive and negative numbers (thanks to `abs`).  

**Example output:**  
```
Enter a number: -9
Absolute value = 9
The square root of a negative number cannot be computed.
Random number [1–n] = 7
```
