# Python basics: variables, data types and arithmetic operations

 This page covers reserved words, naming variables, data types and the precedence of arithmetic operations, with simple examples.

!!! tip "Interactive code 🐍"
    On this page **you can run the code blocks directly in the browser** — change the code and click **▶ Run**. (The first run takes a few seconds while Python loads.)

## 🖨️ The `print()` function

`print()` is a Python function that **prints** values **on the screen**. It is the most frequently used tool when we want to see what is happening in the code.

- Text (a string) is written in quotes: `"..."` or `'...'`.
- One `print()` can take several values, separated by commas — they are printed with spaces between them.

Try it ⬇️ (change the text and run it):

<div class="py-editor">
<script type="text/x-python">
print("Hello, world!")
print("My name is", "Giorgi", "and I am learning Python")
</script>
</div>

## Variables and their types
A **variable** is a place in memory where we store data.  

- Variable names should be descriptive, simple and clear. Here are a few rules:
    * Use only letters (a-z, A-Z), digits (0-9) and the underscore `_`.
    * A name must not start with a digit.
    * Do not use reserved words.
    * In Python, use the `snake_case` style (words separated by `_`).

In Python, a variable is declared simply by assigning it a value:

!!! tip "Opening a file in VS Code:"
    🆚 ++ctrl+o++

## Declaring variables

In Python, declaring a variable is simple: you just assign it a value (=).

<div class="py-editor">
<script type="text/x-python">
# declaring variables
name = "Giorgi"  # a string
age = 20         # an integer (int)
height = 1.75    # a floating-point number (float)
print(name, age, height)  # prints: Giorgi 20 1.75
</script>
</div>

!!! quote "Explanation:" 
    A variable name should be descriptive, e.g. age for an age. <br>
    A variable name must not start with a digit and must not contain special characters (except _). <br>
    Python determines the type of a variable automatically. <br>



## Data types

!!!abstract "The main data types"
    Variables can hold data of different types. The main types are: <br>
    int: integers (e.g. 5, -10) <br>
    float: floating-point numbers (e.g. 3.14, -0.5) <br>
    str: strings (e.g. "hello") <br>
    bool: Boolean values (True, False) <br>
    list: lists (e.g. [1, 2, 3]) <br>
    tuple: tuples (e.g. (1, 2)) <br>
    set: sets (e.g. {1, 2, 3}) <br>
    dict: dictionaries (e.g. {"name": "Ana", "age": 25}) <br>

<div class="py-editor">
<script type="text/x-python">
x = 10          # int
y = 2.5         # float
text = "hi"     # str
is_valid = True # bool
print(type(x), type(y), type(text), type(is_valid))
# prints: <class 'int'> <class 'float'> <class 'str'> <class 'bool'>
</script>
</div>

!!! quote "Explanation:" 
    The type() function shows the type of a variable. <br>
    The data type determines which operations can be performed on a variable. <br>



## Reserved words

!!!danger
    Description: Python has words that are reserved for the language and cannot be used as variable names. <br>
    E.g.: if, else, for, while, True, False, None, and, or, not, def, class, return and others. <br>
    Example:  <br>
    Using a reserved word incorrectly will cause an error! <br>  
    ❌ if = 10 <br>  
    ✅ condition = 10 <br>  
    print(condition)
    

!!! quote "Explanation:"
    The full list of reserved words: import keyword; print(keyword.kwlist). <br>
    Always use descriptive names that do not clash with these words. <br>



!!!abstract "Arithmetic operations:"
    Description: Python lets us perform mathematical operations:  <br>
    + (addition) <br>
    - (subtraction) <br>
    * (multiplication) <br>
    / (division) <br>
    // (floor division) <br>
    % (remainder) <br>
    ** (exponentiation) <br>

<div class="py-editor">
<script type="text/x-python">
a = 10
b = 3

print("Addition:", a + b)        # prints: 13
print("Subtraction:", a - b)     # prints: 7
print("Multiplication:", a * b)  # prints: 30
print("Division:", a / b)        # prints: 3.3333333333333335
print("Floor division:", a // b) # prints: 3
print("Remainder:", a % b)       # prints: 1
print("Power:", a ** b)          # prints: 1000
</script>
</div>

!!! quote "Explanation:"
    / always returns a float, e.g. 10 / 2 = 5.0. <br>
    // returns an integer, e.g. 10 // 3 = 3. <br>
    % gives the remainder of a division. <br>
    ** is used to raise a number to a power. <br>




!!!abstract "Augmented assignment operators:"
    Description: these are operations that make it easier to update a variable's value:   <br>
    += (add and assign) <br>
    -= (subtract and assign) <br>
    *= (multiply and assign) <br>
    /= (divide and assign) <br>
    //= (floor-divide and assign) <br>
    %= (remainder and assign) <br>
    **= (power and assign) <br>

<div class="py-editor">
<script type="text/x-python">
x = 5
x += 3   # the same as x = x + 3
print(x) # prints: 8

x *= 2   # the same as x = x * 2
print(x) # prints: 16

x //= 3  # the same as x = x // 3
print(x) # prints: 5
</script>
</div>

!!! quote "Explanation:"
    Augmented operators make code shorter. <br>
    They are used when a variable's new value depends on its current value. <br>



## Precedence of arithmetic operations

!!!abstract "Precedence of arithmetic operations:"
    Description: Python performs operations in a particular order: <br>
    () – parentheses <br>
    ** – exponentiation <br>
    *, /, //, % – multiplication, division, floor division, remainder <br>
    +, - – addition, subtraction <br>

    !!!warning
        If the precedences are equal, the operations are performed from left to right.

<div class="py-editor">
<script type="text/x-python">
result1 = 2 + 3 * 4
# 3 * 4 = 12, then 2 + 12 = 14
print(result1)
# prints: 14

result2 = (2 + 3) * 4
# 2 + 3 = 5, then 5 * 4 = 20
print(result2)
# prints: 20

result3 = 2 ** 3 * 2
# 2 ** 3 = 8, then 8 * 2 = 16
print(result3)
# prints: 16
</script>
</div>

!!! quote "Explanation:"
    With parentheses ( ) we can change the order in which operations are performed. <br>
    Understanding precedence prevents errors in complex calculations. <br>



## Tasks

!!! note "For the first lesson"
    You do not have to do every task in one lesson. **For a beginner, tasks 1–8 are enough** (variables, arithmetic, precedence). The rest are extra practice, and the `input()`/`math` tasks are at the end, in the **🔥 Challenge** section.

### Task 1: calculating an area

Task: write a program that calculates the area of a rectangle. <br>
Use the variables length and width (integers or floats). Calculate the area (length * width) and print the result.<br>

??? example "💡 Solution"

    ```python

    length = 5.5
    width = 3
    area = length * width
    print("Area of the rectangle:", area)  # prints: Area of the rectangle: 16.5
    ```


### Task 2: calculating a remainder

Task: write a program that calculates how many times the number b fits into the number a (floor division) and what remainder is left. <br>
Use // and %. <br>

??? example "💡 Solution"

    ```python

    a = 17
    b = 5
    quotient = a // b
    remainder = a % b
    print("Result of the division:", quotient)   # prints: 3
    print("Remainder:", remainder)               # prints: 2
    ```


### Task 3: augmented operators

Task: create a variable total that is initially 10. <br>
Increase it by 5, multiply it by 2 and then divide it by 3, using augmented operators. <br>

??? example "💡 Solution"

    ```python

    total = 10
    total += 5   # total = 15
    total *= 2   # total = 30
    total /= 3   # total = 10.0
    print("Final value:", total)  # prints: Final value: 10.0
    ```


### Task 4: using precedence

Task: calculate the expression 5 + 2 * 3 ** 2 twice: once without parentheses and once with parentheses (5 + 2) * 3 ** 2. Print both results.

??? example "💡 Solution"

    ```python

    result1 = 5 + 2 * 3 ** 2  # 3 ** 2 = 9, 2 * 9 = 18, 5 + 18 = 23
    result2 = (5 + 2) * 3 ** 2  # 5 + 2 = 7, 3 ** 2 = 9, 7 * 9 = 63
    print("Without parentheses:", result1)  # prints: 23
    print("With parentheses:", result2)     # prints: 63
    ```


### Task 5: checking a variable's type

Task: create several variables (e.g. num, text, flag) holding data of different types (int, str, bool). <br>
Use the type() function to print their types. <br>

??? example "💡 Solution"

    ```python

    num = 42
    text = "Python"
    flag = True
    print("Type of num:", type(num))   # prints: <class 'int'>
    print("Type of text:", type(text)) # prints: <class 'str'>
    print("Type of flag:", type(flag)) # prints: <class 'bool'>
    ```


### Task 6: declaring variables and checking their type

Create four variables: name (a string), age (an integer), height (a float), is_student (a Boolean). <br> Print each variable's value and its type using the type() function. <br>

??? example "💡 Solution"

    ```python

    name = "Mariam"
    age = 22
    height = 1.65
    is_student = True
    print("Name:", name, "type:", type(name))         # prints: Name: Mariam type: <class 'str'>
    print("Age:", age, "type:", type(age))            # prints: Age: 22 type: <class 'int'>
    print("Height:", height, "type:", type(height))   # prints: Height: 1.65 type: <class 'float'>
    print("Is a student:", is_student, "type:", type(is_student)) # prints: Is a student: True type: <class 'bool'>
    ```

Hint: use descriptive variable names. <br>
Check that the variable name does not clash with reserved words, for example: <br>

- [x] True
- [x] False

### Task 7: simple arithmetic operations

Create two variables  <br>
Use every arithmetic operator (+, -, *, /, //, %, **) and print the results. <br>

??? example "💡 Solution"

    ```python

    a = 15
    b = 4
    print("Addition:", a + b)        # prints: 19
    print("Subtraction:", a - b)     # prints: 11
    print("Multiplication:", a * b)  # prints: 60
    print("Division:", a / b)        # prints: 3.75
    print("Floor division:", a // b) # prints: 3
    print("Remainder:", a % b)       # prints: 3
    print("Power:", a ** b)          # prints: 50625

    a = 10 
    b = 3
    print("Addition:", a + b) # 13 
    print("Subtraction:", a - b) # 7 
    print("Multiplication:", a * b) # 30 
    print("Division:", a / b) # 3.3333333333333335 
    print("Floor division:", a // b) # 3 
    print("Modulus:", a % b) # 1 
    print("Exponentiation:", a ** b) # 1000
    ```

!!! note "Hint:" 
    Note that / returns a float, while // returns an int.

### Task 8: using augmented operators

Create a variable score = 100. Update its value with the following operations: increase it by 20, multiply it by 2, divide it by 5, decrease it by 10. <br>
Use augmented operators (+=, *=, /=, -=). <br>

??? example "💡 Solution"

    ```python

    score = 100
    score += 20   # score = 120
    score *= 2    # score = 240
    score /= 5    # score = 48.0
    score -= 10   # score = 38.0
    print("Final score:", score)  # prints: Final score: 38.0
    ```

Hint: check that /= returns a float when the result of the division is fractional.

### Task 9: operator precedence

Calculate the following expressions:  

??? example "💡 Solution"

    ```python
    10 + 5 * 2  
    (10 + 5) * 2  
    2 ** 3 * 4 + 1  
    2 ** (3 * 4) + 1 



    result1 = 10 + 5 * 2          # 5 * 2 = 10, 10 + 10 = 20
    result2 = (10 + 5) * 2        # 10 + 5 = 15, 15 * 2 = 30
    result3 = 2 ** 3 * 4 + 1      # 2 ** 3 = 8, 8 * 4 = 32, 32 + 1 = 33
    result4 = 2 ** (3 * 4) + 1    # 3 * 4 = 12, 2 ** 12 = 4096, 4096 + 1 = 4097
    print("Result 1:", result1)   # prints: 20
    print("Result 2:", result2)   # prints: 30
    print("Result 3:", result3)   # prints: 33
    print("Result 4:", result4)   # prints: 4097
    ```

Hint: remember that ** has the highest precedence, then *, /, //, %, and finally +, -. Parentheses let you change the order.

### Task 10: the arithmetic mean

Write a program that calculates the arithmetic mean of three numbers (num1, num2, num3). <br>
Use variables and print the result. <br>

??? example "💡 Solution"

    ```python

    num1 = 10
    num2 = 20
    num3 = 30
    average = (num1 + num2 + num3) / 3
    print("Average:", average)  # prints: Average: 20.0
    ```

Hint: division (/) always returns a float.

### Task 11: calculating a student's GPA

Task: calculate a student's GPA (Grade Point Average) from the scores in three subjects. <br>
Use the variables grade1, grade2, grade3 with the following values: grade1 = 85, grade2 = 90, grade3 = 78. <br>
 The GPA is calculated with the formula: gpa = (grade1 + grade2 + grade3) / 3. <br>
 Print the GPA.  <br>

??? example "💡 Solution"

    ```python


    grade1 = 85
    grade2 = 90
    grade3 = 78
    gpa = (grade1 + grade2 + grade3) / 3  # (85 + 90 + 78) / 3 = 253 / 3 = 84.333...
    print("Student's GPA:", gpa)  # prints: Student's GPA: 84.33333333333333
    ```

!!! quote "Explanation:"
    The variables grade1, grade2, grade3 are of type int, because the scores are whole numbers. <br>
    The parentheses (grade1 + grade2 + grade3) make sure the addition is done before the division. <br>
    Division (/) returns a float, so the result is a fractional number. <br>
    For the GPA, the sum of the three scores is divided by the number of subjects (3). <br>

Tips 

Use descriptive variable names, e.g. grade1, gpa, so that the code is easy to understand. <br>
Use print() to check the result. <br>
If you like, try other scores (e.g. 92, 76, 88) and calculate a new GPA. <br>
Remember that division (/) always returns a float, even when the result is a whole number. <br>

### Task 12: raising to a power

Write a program that calculates base to the power of power, using the ** operator. <br>
Try base = 2 and power = 3, then base = 5 and power = 4. <br>

??? example "💡 Solution"

    ```python

    base = 2
    power = 3
    result = base ** power
    print(base, "to the power", power, ":", result)  # prints: 2 to the power 3 : 8

    base = 5
    power = 4
    result = base ** power
    print(base, "to the power", power, ":", result)  # prints: 5 to the power 4 : 625
    ```

Hint: the ** operator is used to raise to a power. Try a negative power too.

### Task 13: updating a variable

Create a variable counter = 0. Update it 5 times with the following operations: += 2, *= 3, -= 4, /= 2, += 10. <br>
Print it after each step. <br>

??? example "💡 Solution"

    ```python

    counter = 0
    counter += 2
    print("Step 1:", counter)  # prints: 2
    counter *= 3
    print("Step 2:", counter)  # prints: 6
    counter -= 4
    print("Step 3:", counter)  # prints: 2
    counter /= 2
    print("Step 4:", counter)  # prints: 1.0
    counter += 10
    print("Step 5:", counter)  # prints: 11.0
    ```

Hint: watch how the variable's type changes (int → float) after the /= operation.


### Task 14: avoiding reserved words

Try to create a variable named for or while and see the error. <br>
Then change the name to a descriptive one (e.g. loop_count) and use it to double a number. <br>

??? example "💡 Solution"

    ```python

    # wrong:
    # for = 5  # raises a SyntaxError

    # correct:
    loop_count = 5
    loop_count *= 2
    print("Doubled:", loop_count)  # prints: Doubled: 10
    ```

Hint: use import keyword; print(keyword.kwlist) to see the reserved words.


### Task 15: calculating a remainder

Calculate the remainder when the number n = 25 is divided by m = 7. <br>
Use the % operator. <br>
Also calculate the result of floor division (//). <br>

??? example "💡 Solution"

    ```python

    n = 25
    m = 7
    remainder = n % m  # 25 ÷ 7 = 3 (whole) with remainder 4
    quotient = n // m  # 25 ÷ 7 = 3 (the whole part)
    print("Remainder:", remainder)  # prints: Remainder: 4
    print("Floor division:", quotient)  # prints: Floor division: 3
    ```

!!! quote "Explanation:" 
    % returns the remainder, while // returns the whole part of the division. <br>
    The results of both operations are of type int. <br>
 
### Task 16: converting Fahrenheit to Celsius

Convert a temperature from Fahrenheit to Celsius using the formula: C = (F - 32) * 5 / 9. <br>
Use the variable fahrenheit = 68. Print the Celsius value. <br>

??? example "💡 Solution"

    ```python


    fahrenheit = 68
    celsius = (fahrenheit - 32) * 5 / 9  # (68 - 32) * 5 / 9 = 36 * 5 / 9 = 20
    print("Celsius:", celsius)  # prints: Celsius: 20.0
    ```

!!! quote "Explanation:" 
    The parentheses (fahrenheit - 32) make sure the subtraction is done before the multiplication. <br>
    Division (/) returns a float. <br>

### Task 17: converting Celsius to Fahrenheit

Convert a temperature from Celsius to Fahrenheit using the formula: F = C * 9 / 5 + 32. <br>
Use the variable celsius = 25. <br>
Print the Fahrenheit value. <br>

??? example "💡 Solution"

    ```python


    celsius = 25
    fahrenheit = celsius * 9 / 5 + 32  # 25 * 9 / 5 + 32 = 45 + 32 = 77
    print("Fahrenheit:", fahrenheit)  # prints: Fahrenheit: 77.0
    ```


!!! quote "Explanation:" 
    Multiplication and division (*, /) are done before addition (+). <br>
    The result is a float because of the division. <br>

### Task 18: converting metres to kilometres

Convert a distance from metres to kilometres. <br>
Use the variable meters = 2500. Formula: kilometers = meters / 1000. <br>
Print the result. <br>

??? example "💡 Solution"

    ```python


    meters = 2500
    kilometers = meters / 1000  # 2500 / 1000 = 2.5
    print("Kilometres:", kilometers)  # prints: Kilometres: 2.5
    ```

!!! quote "Explanation:" 
    Division (/) returns a float. <br>
    1 kilometre = 1000 metres. <br>
 
### Task 19: converting kilometres to metres

Convert a distance from kilometres to metres. <br>
Use the variable kilometers = 3. <br>
Formula: meters = kilometers * 1000. <br>
Print the result.

??? example "💡 Solution"

    ```python


    kilometers = 3
    meters = kilometers * 1000  # 3 * 1000 = 3000
    print("Metres:", meters)  # prints: Metres: 3000
    ```

!!! quote "Explanation:" 
    Multiplying two integers gives an integer; if one of the numbers <br> 
    were a float, the result would be a float. 

### Task 20: a simple conversion (metres to feet)

Convert a distance from metres to feet. <br>
Use the variable meters = 10. <br>
Formula: feet = meters * 3.28084. <br>
Print the result.

??? example "💡 Solution"

    ```python


    meters = 10
    feet = meters * 3.28084  # 10 * 3.28084 = 32.8084
    print("Feet:", feet)  # prints: Feet: 32.8084
    ```

!!! quote "Explanation:" 
    1 metre ≈ 3.28084 feet. <br>
    The result is a float. <br>

### Task 21: augmented operators for a conversion

Create a variable distance = 500 (in metres). <br>
Convert it to kilometres (/= 1000), then double it (*= 2), and finally decrease it by 1 (-= 1). <br> Print the result of each step. <br>

??? example "💡 Solution"

    ```python


    distance = 500
    print("Initial distance (in metres):", distance)  # 500
    distance /= 1000  # 500 / 1000 = 0.5
    print("In kilometres:", distance)  # 0.5
    distance *= 2     # 0.5 * 2 = 1.0
    print("Doubled:", distance)  # 1.0
    distance -= 1     # 1.0 - 1 = 0.0
    print("Final value:", distance)  # 0.0
    ```

!!! quote "Explanation:" 
    Augmented operators simplify calculations. <br>
    /= returns a float. <br>


### Task 22: the area and perimeter of a rectangle

Calculate the area (area = length * width) and perimeter (perimeter = 2 * (length + width)) of a rectangle using variables. <br>
Use length = 6 and width = 4. <br>
Print both results. <br>

??? example "💡 Solution"

    ```python


    length = 6
    width = 4
    area = length * width  # 6 * 4 = 24
    perimeter = 2 * (length + width)  # 2 * (6 + 4) = 2 * 10 = 20
    print("Area of the rectangle:", area)  # prints: Area of the rectangle: 24
    print("Perimeter of the rectangle:", perimeter)  # prints: Perimeter of the rectangle: 20
    ```

!!! quote "Explanation:" 
    length and width are int variables. <br>
    The parentheses (length + width) make sure the addition is done before the multiplication. <br>
    The results are of type int, because only whole numbers are used. <br>

### Task 23: the area and perimeter of a square

Calculate the area (area = side * side) and perimeter (perimeter = 4 * side) of a square using a variable. <br>
Use side = 5. <br>
Print both results. <br>

??? example "💡 Solution"

    ```python


    side = 5
    area = side * side  # 5 * 5 = 25
    perimeter = 4 * side  # 4 * 5 = 20
    print("Area of the square:", area)  # prints: Area of the square: 25
    print("Perimeter of the square:", perimeter)  # prints: Perimeter of the square: 20
    ```

!!! quote "Explanation:" 
    side is an int variable. <br>
    The area uses multiplication, and the perimeter uses multiplication by 4. <br>
    The results are of type int. <br>

### Task 24: the volume of a cuboid

Calculate the volume of a cuboid (volume = length * width * height) using variables. <br>
Use length = 3, width = 4, height = 5. <br>
Print the result. <br>

??? example "💡 Solution"

    ```python


    length = 3
    width = 4
    height = 5
    volume = length * width * height  # 3 * 4 * 5 = 60
    print("Volume of the cuboid:", volume)  # prints: Volume of the cuboid: 60
    ```

!!! quote "Explanation:" 
    All the variables (length, width, height) are of type int. <br>
    Multiplication is done from left to right, so no parentheses are needed. <br>
    The result is of type int. <br>

### Task 25: the volume and surface area of a cube

Calculate the volume (volume = side * side * side) and the surface area (surface_area = 6 * side * side) of a cube using a variable. <br>
Use side = 2. <br>
Print both results. <br>

??? example "💡 Solution"

    ```python


    side = 2
    volume = side * side * side  # 2 * 2 * 2 = 8
    surface_area = 6 * side * side  # 6 * 2 * 2 = 24
    print("Volume of the cube:", volume)  # prints: Volume of the cube: 8
    print("Surface area of the cube:", surface_area)  # prints: Surface area of the cube: 24
    ```

!!! quote "Explanation:" 
    side is an int variable. <br>
    The volume uses three-fold multiplication, and the surface area is the area of 6 faces. <br>
    The results are of type int. <br>

### Task 26: updating the area of a rectangle

Task: create two variables, length = 10 and width = 5. <br>
Calculate the area of the rectangle (area = length * width). <br>
Then increase length by 2 and width by 3 with augmented operators (+=) and calculate the area again. <br> Print both areas. <br>

??? example "💡 Solution"

    ```python


    length = 10
    width = 5
    area = length * width  # 10 * 5 = 50
    print("Initial area:", area)  # prints: Initial area: 50

    length += 2  # 10 + 2 = 12
    width += 3   # 5 + 3 = 8
    new_area = length * width  # 12 * 8 = 96
    print("Updated area:", new_area)  # prints: Updated area: 96
    ```


!!! quote "Explanation:" 
    += makes it easy to update a variable. <br>
    Both areas are of type int, because whole numbers are used. <br>

### Task 27: comparing perimeter and area

Calculate the area (area = length * width) and perimeter (perimeter = 2 * (length + width)) of a rectangle with length = 7 and width = 3. <br>
Then use an augmented operator to double length (*= 2) and calculate the area and perimeter again. <br>
Print all the results. <br>

??? example "💡 Solution"

    ```python


    length = 7
    width = 3
    area = length * width  # 7 * 3 = 21
    perimeter = 2 * (length + width)  # 2 * (7 + 3) = 20
    print("Initial area:", area)  # prints: Initial area: 21
    print("Initial perimeter:", perimeter)  # prints: Initial perimeter: 20

    length *= 2  # 7 * 2 = 14
    new_area = length * width  # 14 * 3 = 42
    new_perimeter = 2 * (length + width)  # 2 * (14 + 3) = 34
    print("Updated area:", new_area)  # prints: Updated area: 42
    print("Updated perimeter:", new_perimeter)  # prints: Updated perimeter: 34
    ```

!!! quote "Explanation:" 
    *= 2 doubles the value of length. <br>
    The parentheses (length + width) ensure the correct precedence. <br>
    The results are of type int. <br>

### Task 28: updating the volume of a cuboid

Calculate the volume of a cuboid (volume = length * width * height) with length = 2, width = 3, height = 4. <br>
Then triple height with an augmented operator (*= 3) and calculate the volume again. <br> 
Print both volumes. <br>

??? example "💡 Solution"

    ```python


    length = 2
    width = 3
    height = 4
    volume = length * width * height  # 2 * 3 * 4 = 24
    print("Initial volume:", volume)  # prints: Initial volume: 24

    height *= 3  # 4 * 3 = 12
    new_volume = length * width * height  # 2 * 3 * 12 = 72
    print("Updated volume:", new_volume)  # prints: Updated volume: 72
    ```


!!! quote "Explanation:" 
    *= 3 makes height three times larger. <br>
    The volume stays of type int, because every variable is a whole number. <br>

## Tips 

Always use print() to check intermediate results. <br>
Use descriptive variable names (e.g. length, width, area) so that the code is easy to understand. <br>
If you get an error, read the error message carefully. <br>
Use parentheses to make complex expressions clear. <br>
Pay attention to operator precedence; use parentheses if you are not sure about the order. <br>
Try different values to see how the result changes. <br>
If only whole numbers are used, the result will be an int. If division (/) is used, the result will be a float. <br>


---

## 🔥 Challenge — extra tasks (optional)

!!! warning "Harder — beyond the scope of the first lesson"
    These tasks use `input()`, the `math` module and formatting (`:.2f`). Try them once you can handle the basic tasks above.

### Challenge 1: Pythagoras' theorem

Write a program that calculates the length of the hypotenuse of a triangle using Pythagoras' theorem (c = √(a² + b²)). Use two variables a and b (the legs) and the math.sqrt() function to compute the square root. Print the result.

??? example "💡 Solution"

    ```python
    import math

    a = 3
    b = 4
    c = math.sqrt(a ** 2 + b ** 2)  # 3² + 4² = 9 + 16 = 25, √25 = 5
    print("Hypotenuse:", c)  # prints: Hypotenuse: 5.0
    ```

!!! note "Hint:"  
    To use math.sqrt() you need import math. <br>
    Make sure a and b are positive numbers. <br>
    The result will be a float. <br>



### Challenge 2: using the remainder

Write a program that checks whether a number n is a multiple of 3, using the % operator. If the remainder is 0, print "is a multiple of 3".

??? example "💡 Solution"

    ```python
    n = 9
    if n % 3 == 0:
        print(n, "is a multiple of 3")  # prints: 9 is a multiple of 3
    else:
        print(n, "is not a multiple of 3")
    ```

!!! note "Hint:" 
    Use % to compute the remainder. <br>
    Try different values of n. <br>


### Challenge 3: Pythagoras' theorem (extended)

Write a program that calculates the hypotenuse of a triangle from the legs a and b. Ask the user to enter a and b (with the input() function), convert them to float, calculate the hypotenuse and print the result to two decimal places (:.2f).

??? example "💡 Solution"

    ```python
    import math

    a = float(input("Enter the first leg: "))   # e.g. 6
    b = float(input("Enter the second leg: "))  # e.g. 8
    c = math.sqrt(a ** 2 + b ** 2)
    print(f"Hypotenuse: {c:.2f}")  # prints: Hypotenuse: 10.00
    ```

!!! note "Hint:" 
    input() returns a string, so use float() to convert it. <br>
    The {c:.2f} format prints the number with two decimal places. <br>
    Make sure the values entered are positive. <br>


### Challenge 4: converting Fahrenheit to Celsius

Write a program that converts a temperature from Fahrenheit to Celsius (C = (F - 32) * 5 / 9). Ask the user to enter the Fahrenheit value, calculate the Celsius value and print the result.

??? example "💡 Solution"

    ```python
    fahrenheit = float(input("Enter the temperature in Fahrenheit: "))  # e.g. 98.6
    celsius = (fahrenheit - 32) * 5 / 9
    print(f"Temperature in Celsius: {celsius:.2f}")  # prints: Temperature in Celsius: 37.00
    ```

!!! note "Hint:"
    Use the parentheses (fahrenheit - 32) to control the precedence.


### Challenge 5: calculating a distance

Write a program that calculates the distance between two points on a coordinate plane (distance = √((x2 - x1)² + (y2 - y1)²)). Ask the user to enter x1, y1, x2, y2 and print the distance in the :.2f format.

??? example "💡 Solution"

    ```python
    import math

    x1 = float(input("Enter x1: "))  # e.g. 0
    y1 = float(input("Enter y1: "))  # e.g. 0
    x2 = float(input("Enter x2: "))  # e.g. 3
    y2 = float(input("Enter y2: "))  # e.g. 4
    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    print(f"Distance: {distance:.2f}")  # prints: Distance: 5.00
    ```

!!! note "Hint:"
    This task uses Pythagoras' theorem. Use math.sqrt() and parentheses for the correct precedence.
