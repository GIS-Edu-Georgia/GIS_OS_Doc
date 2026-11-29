# Loop statements

## Introduction
A loop is used when the same block of code needs to be executed many times.  
Python has two main loops:
- **for** – when we know in advance how many times the loop should run;
- **while** – when the loop continues until a certain condition is met.

---

## The for loop
The `for` loop is used to go through the elements of a list, a string or a range of numbers.

```python
# print the numbers from 0 to 4
for i in range(5):
    print(i)
```

```python
# print each letter of a string
for ch in "Python":
    print(ch)
```

---

## The while loop
The `while` loop continues as long as the condition is True.

```python
x = 0
while x < 5:
    print(x)
    x += 1
```

If the condition never becomes False, you get an infinite loop.

---

## [1] Controlling loops

### break
Stops the loop entirely.
```python
for i in range(10):
    if i == 5:
        break
    print(i)
# prints 0 to 4
```

### continue
Skips the current iteration and moves on to the next one.
```python
for i in range(5):
    if i == 2:
        continue
    print(i)
# prints 0,1,3,4
```

### else in a loop
The `else` part runs when the loop finishes normally (without `break`).

```python
for i in range(3):
    print(i)
else:
    print("The loop finished successfully!")
```

---

## Practical exercise #2

**Task:**  
Have the user enter a number and compute its factorial (n!).  
Use both a `for` and a `while` loop.

```python
# with a for loop
n = int(input("Enter a number: "))
fact = 1
for i in range(1, n+1):
    fact *= i
print("Factorial (for) =", fact)

# with a while loop
m = n
fact2 = 1
while m > 0:
    fact2 *= m
    m -= 1
print("Factorial (while) =", fact2)
```

**Analysis:**  
- In the `for` loop the range is known in advance.  
- The `while` loop continues as long as the condition (`m > 0`) holds.  
- In both cases the result is the same.
