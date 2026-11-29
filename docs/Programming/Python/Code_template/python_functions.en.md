# 🧩 Functions in Python

A function is a block of code that performs a specific task.  
It is called whenever needed and reduces code repetition.

---

## 🔹 Why do we use functions?
- The code becomes shorter and easier to understand  
- It is easy to change and debug  
- One function can be used many times on different data  

---

## 🔹 Creating a function (with the `def` keyword)

A function is created with the keyword `def` followed by its name.  
Inside it is the action, and optionally a return value with `return`.

## 🔹 A function without parameters | calling the function

```python
def greet():
    print("Hello!")
greet()
```
📘 Result:
Hello!


## 🔹 A function with parameters | calling the function
Parameters are the variables a function receives when we call it.

```python

def greet(name):
    print("Hello,", name, "!")
    
greet("Giorgi")
```
📘 Result:
Hello, Giorgi !

## 🔹 A default parameter
If the caller does not pass a value, the function uses the default one.

```python
def greet(name="Giorgi"):
    print("Hello,", name, "!")

greet()
greet("Nino")
```
📘 Result:

Hello, Giorgi ! <br>
Hello, Nino !

## 🔹 A function that returns a value (return)
```python

def square(x):
    return x * x

result = square(5)
print("The square of the number is:", result)
```
📘 Result:
The square of the number is: 25

## 🔹 An anonymous (lambda) function
If a function is very short, we can use a lambda.

```python
square = lambda x: x * x
print("The square of 4 is:", square(4))
```
📘 Result:
The square of 4 is: 16

## 🧠 Practical tasks

- Write a function hello_world() that prints the text "Hello, World!" <br>

- Create a function add(a, b) that returns the sum of two numbers. <br>

- Change the previous function so that if the second number is not passed, its value is 0. <br>

- Write a function is_even(n) that returns True if the number is even. <br>

- Use a lambda to create a short function that returns three times a number. <br>

- Create a function greet_user(name, lang="ka") that prints: <br>

"გამარჯობა" (Georgian for "Hello") if lang="ka" <br>

"Hello" if lang="en" <br>

- Write a function that takes a list and prints only the even numbers. <br>


---


- Task 1: factorial

Write a function factorial(n) that computes the factorial of n (n! = 1 * 2 * ... * n).
Example: factorial(5) → 120
The function must take one parameter, n.


- Task 2: a greeting with a default parameter

Create a function say_hello(name="Guest") that prints "Hello, [name]!". If no name is passed, it should use "Guest".


- Task 3: the sum of squares

Write a function sum_of_squares(n) that computes the sum of the squares of the numbers from 1 to n (1² + 2² + ... + n²).
Example: sum_of_squares(3) → 14 (1² + 2² + 3² = 1 + 4 + 9 = 14).


- Task 4: a lambda function

Use a lambda function that computes the cube of a given number (x³).
Example: (lambda x: x**3)(4) → 64.


- Task 5: a simple calculator

Create a function calculate(a, b, operation="add") that performs the given operation (addition, subtraction, multiplication) on two numbers. If no operation is given, it adds by default.



!!! tip "Tip"
    Use the def keyword to define functions. <br>
    With return, a function can return a value. <br>
    Use lambda functions only for simple operations. <br>
    Always check that the input is valid (e.g. negative numbers for factorial). <br>





---


```python
def hello_world():
    print("Hello, World!")


def add(a, b=0):
    return a + b


def is_even(n):
    return n % 2 == 0


triple = lambda x: x * 3


def greet_user(name, lang="ka"):
    if lang == "ka":
        print("გამარჯობა")
    elif lang == "en":
        print("Hello")


def print_even_numbers(numbers):
    for n in numbers:
        if n % 2 == 0:
            print(n)


def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def say_hello(name="Guest"):
    print(f"Hello, {name}!")


def sum_of_squares(n):
    return sum(i**2 for i in range(1, n + 1))


cube = lambda x: x ** 3


def calculate(a, b, operation="add"):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    else:
        return None

```

- Greeting
**Description:** write a function that takes a name and returns a greeting.
Requirement: use return.

```python
# example
print(greet("Anna"))  # "Hello, Anna!"

```

- Square

**Description:** write a function that returns the square of a number.
```python
# example
print(square(5))  # 25

```

- The larger of two numbers
**Description:** write a function that returns the larger of two numbers (you do not need max).

```python
# example
print(max_of_two(3, 7))  # 7

```
- Even or odd?

**Description:** write a function that checks whether a number is even or odd.
```python
# example
print(is_even(4))   # True
print(is_even(5))   # False

```
- Factorial

**Description:** write a recursive function that computes the factorial.

```python
# example
print(factorial(5))  # 120
```

- String length
**Description:** write a function that returns the length of a string (without len()).

```python
# example
print(str_length("hello"))  # 5

```

- Positive
**Description:** write a function that checks whether a number is positive.
```python
# example
print(is_positive(-3))  # False
print(is_positive(0))   # False
print(is_positive(5))   # True

```
- Arithmetic mean
**Description:** write a function that computes the mean of two numbers.
```python
# example
print(average(10, 20))  # 15.0

```

- Repeating a string

**Description:** write a function that returns a string repeated n times.
```python
# example
print(repeat("ha", 3))  # "hahaha"

```
- The area of a triangle

**Description:** write a function that computes the area of a triangle (base × height / 2).
```python
# example
print(triangle_area(6, 8))  # 24.0

```
- Word count
**Description:** write a function that counts the words in a sentence.
```python

# example
print(word_count("hello how are"))  # 3
```

- Sum of digits
**Description:** write a function that computes the sum of the digits of an integer.

```python
# example
print(digit_sum(1234))  # 10

```

- The minimum of three numbers
**Description:** write a function that returns the smallest of three numbers (do not use min).

```python
# example
print(min_of_three(5, 2, 8))  # 2

```

---

## 1. Greeting
```python
def greet(name):
    # returns: "Hello, [name]!"
    pass
```
```python
print(greet("Anna"))  # Hello, Anna!
```

---

## 2. The square of a number
```python
def square(num):
    # returns the square of the number
    pass
```
```python
print(square(7))  # 49
```

---

## 3. The larger of two numbers
```python
def max_of_two(a, b):
    # returns the larger one (using if)
    pass
```
```python
print(max_of_two(10, 4))  # 10
```

---

## 4. Even or odd?
```python
def is_even(n):
    # returns True if even, False if odd
    pass
```
```python
print(is_even(6))   # True
print(is_even(9))   # False
```

---

## 5. Factorial (recursion)
```python
def factorial(n):
    # 5! = 5 × 4 × 3 × 2 × 1 = 120
    pass
```
```python
print(factorial(5))  # 120
```

---

## 6. String length (without `len()`)
```python
def str_length(text):
    # counts the number of characters
    pass
```
```python
print(str_length("hello"))  # 5
```

---

## 7. Is it positive?
```python
def is_positive(num):
    # True if > 0, False if <= 0
    pass
```
```python
print(is_positive(5))   # True
print(is_positive(-2))  # False
print(is_positive(0))   # False
```

---

## 8. Arithmetic mean
```python
def average(a, b):
    # (a + b) / 2
    pass
```
```python
print(average(10, 20))  # 15.0
```

---

## 9. Repeating a string
```python
def repeat(text, times):
    # "ha" × 3 → "hahaha"
    pass
```
```python
print(repeat("ha", 3))  # hahaha
```

---

## 10. The area of a triangle
```python
def triangle_area(base, height):
    # area = (base × height) / 2
    pass
```
```python
print(triangle_area(5, 10))  # 25.0
```

---

## 11. The number of words in a sentence
```python
def word_count(sentence):
    # "hello world" → 2
    pass
```
```python
print(word_count("hello world python"))  # 3
```

---

## 12. The sum of the digits of a number
```python
def digit_sum(number):
    # 123 → 1 + 2 + 3 = 6
    pass
```
```python
print(digit_sum(1234))  # 10
```

---

## 13. Checking for a palindrome
```python
def is_palindrome(text):
    # "radar" → True, "python" → False
    pass
```
```python
print(is_palindrome("radar"))     # True
print(is_palindrome("salami"))    # False
```

---

## 14. The minimum of three numbers
```python
def min_of_three(a, b, c):
    # do not use `min()`
    pass
```
```python
print(min_of_three(5, 2, 8))  # 2
```

---

## 15. Reversing a string (without slicing)
```python
def reverse_string(text):
    # "python" → "nohtyp"
    pass
```
```python
print(reverse_string("python"))  # nohtyp
```

---

**Note:**  
Every function must start with `def` and return its result with `return` (where needed).  
Use `if`, `for`, `while` and recursion, depending on the difficulty.


> **Tip:** use `assert` or `print` to check the results.

---

## 1. `greet(name)`
```python
def test_greet():
    assert greet("Anna") == "Hello, Anna!"
    assert greet("Giorgi") == "Hello, Giorgi!"
    print("greet() — PASS")
```

---

## 2. `square(num)`
```python
def test_square():
    assert square(5) == 25
    assert square(0) == 0
    assert square(-4) == 16
    print("square() — PASS")
```

---

## 3. `max_of_two(a, b)`
```python
def test_max_of_two():
    assert max_of_two(3, 7) == 7
    assert max_of_two(10, 5) == 10
    assert max_of_two(-2, -5) == -2
    print("max_of_two() — PASS")
```

---

## 4. `is_even(n)`
```python
def test_is_even():
    assert is_even(4) == True
    assert is_even(7) == False
    assert is_even(0) == True
    print("is_even() — PASS")
```

---

## 5. `factorial(n)`
```python
def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(3) == 6
    print("factorial() — PASS")
```

---

## 6. `str_length(text)`
```python
def test_str_length():
    assert str_length("") == 0
    assert str_length("a") == 1
    assert str_length("hello") == 5
    assert str_length("Python 3") == 8
    print("str_length() — PASS")
```

---

## 7. `is_positive(num)`
```python
def test_is_positive():
    assert is_positive(5) == True
    assert is_positive(0) == False
    assert is_positive(-3) == False
    print("is_positive() — PASS")
```

---

## 8. `average(a, b)`
```python
def test_average():
    assert average(10, 20) == 15.0
    assert average(0, 0) == 0.0
    assert average(-5, 5) == 0.0
    print("average() — PASS")
```

---

## 9. `repeat(text, times)`
```python
def test_repeat():
    assert repeat("ha", 3) == "hahaha"
    assert repeat("a", 1) == "a"
    assert repeat("test", 0) == ""
    print("repeat() — PASS")
```

---

## 10. `triangle_area(base, height)`
```python
def test_triangle_area():
    assert triangle_area(6, 8) == 24.0
    assert triangle_area(5, 10) == 25.0
    assert triangle_area(0, 10) == 0.0
    print("triangle_area() — PASS")
```

---

## 11. `word_count(sentence)`
```python
def test_word_count():
    assert word_count("hello") == 1
    assert word_count("hello world") == 2
    assert word_count("  a   b  ") == 2
    assert word_count("") == 0
    print("word_count() — PASS")
```

---

## 12. `digit_sum(number)`
```python
def test_digit_sum():
    assert digit_sum(1234) == 10
    assert digit_sum(9) == 9
    assert digit_sum(0) == 0
    assert digit_sum(555) == 15
    print("digit_sum() — PASS")
```

---

## 13. `is_palindrome(text)`
```python
def test_is_palindrome():
    assert is_palindrome("radar") == True
    assert is_palindrome("aba") == True
    assert is_palindrome("salami") == False
    assert is_palindrome("") == True
    assert is_palindrome("a") == True
    print("is_palindrome() — PASS")
```

---

## 14. `min_of_three(a, b, c)`
```python
def test_min_of_three():
    assert min_of_three(5, 2, 8) == 2
    assert min_of_three(3, 3, 3) == 3
    assert min_of_three(-1, -5, 0) == -5
    print("min_of_three() — PASS")
```

---

## 15. `reverse_string(text)`
```python
def test_reverse_string():
    assert reverse_string("python") == "nohtyp"
    assert reverse_string("abc") == "cba"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"
    print("reverse_string() — PASS")
```

---

## Running the full test suite

```python

def run_all_tests():
    test_greet()
    test_square()
    test_max_of_two()
    test_is_even()
    test_factorial()
    test_str_length()
    test_is_positive()
    test_average()
    test_repeat()
    test_triangle_area()
    test_word_count()
    test_digit_sum()
    test_is_palindrome()
    test_min_of_three()
    test_reverse_string()
    print("\nAll tests passed! 🎉")
run_all_tests()
```
