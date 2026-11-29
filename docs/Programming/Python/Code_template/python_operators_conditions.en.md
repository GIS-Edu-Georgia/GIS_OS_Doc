# 🧠 Python – the Boolean type and conditional statements

## 🔹 Introduction
**Making decisions**.  
If a condition is true, we do one thing; if not, we do something else.  
For this, Python has the **Boolean type** and **conditional statements**.

---

## 🔸 The Boolean type

Python has two Boolean values:

```python
True   # true
False  # false
```

> These are not strings, so you must not put them in quotes.

Example:
```python
x = True
y = False

print(x)       # True
print(type(x)) # <class 'bool'>
```

> The Boolean type often appears in comparisons and conditions.

---

## 🔸 Comparison operators

| Operator | Meaning | Example | Result |
|------------|--------------|-----------|----------|
| `==` | equal to | `5 == 5` | True |
| `!=` | not equal to | `5 != 3` | True |
| `>` | greater than | `7 > 4` | True |
| `<` | less than | `3 < 8` | True |
| `>=` | greater than or equal to | `5 >= 5` | True |
| `<=` | less than or equal to | `4 <= 6` | True |

Example:
```python
age = 18
print(age >= 18)   # True
print(age < 21)    # True
print(age == 20)   # False
```

---

## 🔸 Logical operators

| Operator | Meaning | Example | Result |
|------------|-------------|-----------|----------|
| `and` | and | `True and True` | True |
| `or` | or | `True or False` | True |
| `not` | not | `not True` | False |

Example:
```python
a = 5
b = 10

print(a > 3 and b < 15)  # True  (both conditions are true)
print(a > 3 or b > 20)   # True  (at least one is true)
print(not(a == 5))       # False (the condition is true, so not turns it into False)
```

---

## 🔸 Conditional statements

For conditions we use the `if`, `elif`, `else` structure:

```python
if condition:
    # this block runs if the condition is true
elif other_condition:
    # this block runs if the first condition is false but this one is true
else:
    # this runs if none of the conditions held
```

Example:
```python
temperature = 25

if temperature > 30:
    print("It's hot!")
elif temperature >= 20:
    print("It's warm!")
else:
    print("It's cold!")
```

📤 Result:
```
It's warm!
```

---

## 🔸 Nested conditions (nested if)

We can put an `if` block inside another `if` block:

```python
age = 20
citizen = True

if age >= 18:
    if citizen:
        print("You can vote in the elections.")
    else:
        print("Citizenship is required.")
else:
    print("You are not an adult.")
```

📤 Result:
```
You can vote in the elections.
```

---

## 🔸 Practical examples

### 1️⃣ Checking whether a number is positive or negative
```python
num = -5

if num > 0:
    print("The number is positive")
elif num == 0:
    print("It is zero")
else:
    print("It is negative")
```

---

### 2️⃣ Grading a student's score
```python
score = 82

if score >= 90:
    print("Excellent")
elif score >= 75:
    print("Good")
elif score >= 60:
    print("Satisfactory")
else:
    print("Unsatisfactory")
```

---

### 3️⃣ Even or odd
```python
number = 7

if number % 2 == 0:
    print("It is even")
else:
    print("It is odd")
```

---

### 4️⃣ Using and / or
```python
age = 25
has_ticket = True

if age >= 18 and has_ticket:
    print("You can go in to the film")
else:
    print("Entry is not allowed")
```

---

### 5️⃣ The not operator
```python
is_raining = False

if not is_raining:
    print("Let's go for a walk!")
else:
    print("We'd better stay at home.")
```

---

## 🔹 Boolean as the result of other operations

Mathematical comparisons return a Boolean value:
```python
print(10 > 5)    # True
print(10 < 5)    # False
```

We can store these values in a variable:
```python
result = (15 % 2 == 0)
print(result)  # False
```

---

## 🔸 A condition in one line (conditional expression / ternary operator)

Stores the result in one line:
```python
age = 20
status = "adult" if age >= 18 else "minor"
print(status)
```

📤 Result:
```
adult
```

---

## ✅ Summary

- **The Boolean type** → `True` / `False`  
- **Comparison operators** → `==`, `!=`, `>`, `<`, `>=`, `<=`  
- **Logical operators** → `and`, `or`, `not`  
- **Conditional statements** → `if`, `elif`, `else`  
- **Nested conditions** → `if` blocks inside one another  
- **The ternary operator** → a conditional calculation in one line  

---

## 💡 Tasks for students

- Write a program that checks whether a number is a multiple of both 3 and 5.  
Check how a person should dress, depending on the temperature:  
>25° → "T-shirt"  
15–25° → "sweater"  
<15° → "jacket"  
- Create a program that checks whether the user can ride the bus for free:  
(condition: age < 7 or age > 65)


```py title="Tasks.py" linenums="1"

# program 1: check whether a number is a multiple of 3 and 5
number = int(input("Enter a number: "))

if number % 3 == 0 and number % 5 == 0:
    print(f"{number} is a multiple of 3 and 5.")
else:
    print(f"{number} is not a multiple of 3 and 5.")

# program 2: clothing advice by temperature
temperature = float(input("Enter the temperature (C°): "))

if temperature > 25:
    print("T-shirt")
elif 15 <= temperature <= 25:
    print("sweater")
else:
    print("jacket")

# program 3: checking for free travel
age = int(input("Enter your age: "))

if age < 7 or age > 65:
    print("You can ride the bus for free!")
else:
    print("You cannot travel for free.")

```

---


# 💡 Python – practical tasks on logical and conditional operators

## 🔹 Level I – easy (no brain-teasers)
These tasks involve just one or two conditions.

1️⃣ Check whether a number is positive.  
2️⃣ Check whether a number is odd.  
3️⃣ Check whether the values of two variables are equal.  
4️⃣ Check whether a number is greater than 10.  
5️⃣ Check whether a string is empty (`len(text) == 0`).  
6️⃣ Check whether a text starts with the letter "A".  
7️⃣ Check whether a text ends with the character `"!"`.  
8️⃣ Check whether a number is zero.  
9️⃣ Check whether a number is in the range 1 to 100.  
🔟 Check whether the password entered by the user equals `"python"`.

---

## 🔸 Level II – medium difficulty
These tasks need `and`, `or`, `not` or nested conditions.

11️⃣ Check whether a number is a multiple of both 3 and 5 at the same time.  
12️⃣ Check whether the temperature is comfortable (between `20–25` degrees).  
13️⃣ Check whether a person can drive a car (`age >= 18`).  
14️⃣ Check whether free travel is allowed (`age < 7 or age > 65`).  
15️⃣ Check whether a number is positive and even.  
16️⃣ Check that a word is not `"admin"`.  
17️⃣ Check whether a username and a password match (two variables).  
18️⃣ Check whether a year is a leap year (divisible by 4 and not by 100, or divisible by 400).  
19️⃣ Check whether two texts match letter for letter, ignoring case (`.lower()`).  
20️⃣ Check whether a string contains the word `"Python"`.

---

## 🔹 Level III – conditional choice (if / elif / else)

21️⃣ Create a program that prints:  
- `"cold"` if the temperature is < 15  
- `"warm"` if it is between 15 and 25  
- `"hot"` if it is >25  

22️⃣ Check whether a score is enough to pass an exam (>= 60).  
23️⃣ Print a grade according to the score:  
- >=90: "Excellent"  
- 75–89: "Good"  
- 60–74: "Satisfactory"  
- <60: "Unsatisfactory"

24️⃣ Check by the user's age:  
- <13 → "child"  
- 13–17 → "teenager"  
- 18–64 → "adult"  
- >=65 → "pensioner"

25️⃣ Create a program that checks how many digits a number has (`len(str(num))`).

---

## 🔸 Level IV – nested conditions (nested if)

26️⃣ Check whether a student can pass the exam:  
- score ≥ 60  
- attendance ≥ 75%  
If both conditions hold → `"passed"`.

27️⃣ The user enters a username and a password.  
If the username is `"admin"` and the password is `"1234"` → `"Welcome!"`,  
otherwise `"Access denied"`.

28️⃣ If the user enters an age and a citizenship status (True/False),  
print whether they can vote in the elections.

29️⃣ Check whether a number is positive and also even:  
if so → `"positive even"`,  
if it is positive but odd → `"positive odd"`,  
if it is negative → `"negative"`.

30️⃣ Depending on the user's age and whether they have a ticket, print:  
- has a ticket and is an adult → `"You may enter"`  
- has no ticket → `"Buy a ticket"`  
- is a minor → `"Entry is not allowed"`

---

## 🔹 Level V – practical scenarios

31️⃣ A shop discount:  
- if the amount > 100 → 10% discount  
- if the amount > 50 → 5% discount  
- otherwise no discount.

32️⃣ The program checks the strength of a password:  
- length >= 8  
- contains `"@"` or `"!"`  
If both conditions hold → `"strong password"`

33️⃣ The user enters an hour (0–23):  
print the part of the day:  
- 0–11 → `"morning"`  
- 12–17 → `"afternoon"`  
- 18–23 → `"evening"`

34️⃣ Create a program that checks whether a person can be admitted to an event:  
- age >= 18  
- has a ticket  
- a seat is free  
If all the conditions are true → `"Entry allowed"`

35️⃣ Check whether a word is a palindrome (reads the same forwards and backwards).

---

## 🔸 Level VI – creative tasks

36️⃣ Write a program that, depending on the number the user enters, says:
- `"Fizz"` if it is divisible by 3,
- `"Buzz"` if it is divisible by 5,
- `"FizzBuzz"` if it is divisible by both,
- otherwise it prints the number itself.

37️⃣ Create a program that compares two numbers and prints which one is larger, or whether they are equal.  
38️⃣ The user enters a temperature in Celsius — if >30 it prints `"very hot"`,  
if 15–30 `"normal temperature"`,  
if <15 `"cold"`.

39️⃣ Create a program that works out whether a year is a "leap year" and prints a matching message.  
40️⃣ The user enters a score and the program determines whether they can apply for a scholarship (>=85).

---

## 🔹 Level VII – with Boolean variables and calculations

41️⃣ `is_even = (number % 2 == 0)`  
print the text `"even"` if `is_even` is true, otherwise `"odd"`.

42️⃣ The user enters two numbers; check whether both are positive.  
43️⃣ Check whether a text contains `"python"` or `"java"`.  
44️⃣ Check that a text is not empty (`not text`).  
45️⃣ Check whether a student attended the exam and passed it (two Boolean variables).  
46️⃣ Use the ternary operator:
```python
result = "even" if num % 2 == 0 else "odd"
```
47️⃣ Likewise, write ternary examples for temperature and age.  
48️⃣ Write a program that converts a text to lowercase and checks for the word `"python"`.  
49️⃣ Write a small game model: if the user guesses the number → `"Congratulations!"`, otherwise `"Try again!"`.  
50️⃣ Create a Boolean variable `has_permission = True` and check whether the user can log in to a site.

---

📘 **Key idea**:  
Conditional statements let **the program "think"**, i.e. act according to logic — just as we make decisions in everyday life.

Explanation: the Boolean variable has_permission decides whether entry is allowed.

Additional note
You can test each example with different values, so that students see different results. `input()` can be added if user interaction is needed.
