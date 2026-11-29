# Practical 1

!!! tip "Interactive code"
    The solutions below **run directly in the browser** — change the code and click **▶ Run**. `input()` opens an input dialog. (The first run takes a few seconds while Python loads.)

## 📦 The volume of a rectangular box (Python – basic level)

[Codewars](https://www.codewars.com/kata/58261acb22be6e2ed800003a) <br>
Bob needs a simple way to quickly calculate the volume of a rectangular cuboid (i.e. a box).  
He knows three values:  

- **length**
- **width**
- **height**

The volume must be calculated from these values **without functions**, using only **variables**, **mathematical operations** and **conditional statements**.

Every number entered must be greater than or equal to 1.0.

---

## 💡 Solution

<div class="py-editor">
<script type="text/x-python">
# enter the values
length = float(input("Enter the length: "))
width = float(input("Enter the width: "))
height = float(input("Enter the height: "))

# calculate the volume
volume = length * width * height

# conditional check
if length <= 0 or width <= 0 or height <= 0:
    print("The volume cannot be calculated! Enter positive values.")
else:
    print("The volume of the box is:", volume)
</script>
</div>

---

## 🔢 Raising the last digit of one two-digit number to the power of another's (Python – basic level)

Write a program that:

1. asks for **two two-digit numbers**;  
2. finds the **digits** these numbers end with;  
3. raises the last digit of the first number to the **power** of the digit the second number ends with;  
4. prints the result.

---

## 💡 Solution

<div class="py-editor">
<script type="text/x-python">
# enter two two-digit numbers
num1 = int(input("Enter the first two-digit number: "))
num2 = int(input("Enter the second two-digit number: "))

# find the last digits
last1 = num1 % 10
last2 = num2 % 10

# raise the first last digit to the power of the second last digit
result = last1 ** last2

# show the result
print("The last digit of the first number is:", last1)
print("The last digit of the second number is:", last2)
print("Result (", last1, "^", last2, ") =", result)
</script>
</div>

--- 

## 🚴‍♂️ Nathan's hydration problem (Python – basic level)

Nathan loves cycling.  
He knows that staying hydrated is important, so for every **1 hour of cycling** he drinks **0.5 litres of water**.

Given the time **in hours**, calculate **how many litres of water Nathan will drink**;  
the result must be **rounded down (to a whole number)**.

---

## 💡 Solution

<div class="py-editor">
<script type="text/x-python">
# enter the time
time = float(input("Enter the time in hours: "))

# calculation: 0.5 litres of water per hour
litres = time * 0.5

# round down to a whole number
litres = int(litres)

# show the result
print("Nathan will drink", litres, "litres of water.")
</script>
</div>


---

## 🔢 The mean of the last digits of two two-digit numbers (Python – basic level)

Write a program that:

1. asks for two **two-digit numbers**;  
2. finds the **digits** these numbers end with;  
3. calculates the **arithmetic mean** of these digits.


## 💡 Solution

<div class="py-editor">
<script type="text/x-python">
# enter two two-digit numbers
num1 = int(input("Enter the first two-digit number: "))
num2 = int(input("Enter the second two-digit number: "))

# find the last digits
last1 = num1 % 10
last2 = num2 % 10

# arithmetic mean
average = (last1 + last2) / 2

# show the result
print("Last digit of the first number:", last1)
print("Last digit of the second number:", last2)
print("The arithmetic mean of the last digits is:", average)
</script>
</div>
