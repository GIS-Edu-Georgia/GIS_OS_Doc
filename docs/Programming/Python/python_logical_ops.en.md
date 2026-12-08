# Logical and comparison operators

## Comparison operators
Comparison operators are used to compare two values.  
The result of a comparison is always a **Boolean** value (True or False).

| Operator | Example | Meaning |
|-----------|-----------|--------------|
| `==`      | `x == y` | equal to |
| `!=`      | `x != y` | not equal to |
| `>`       | `x > y`  | greater than |
| `<`       | `x < y`  | less than |
| `>=`      | `x >= y` | greater than or equal to |
| `<=`      | `x <= y` | less than or equal to |

Example:
```python
a = 10
b = 5

print(a == b)  # False
print(a > b)   # True
print(a <= b)  # False
```

---

## Logical operators
Logical operators are used to combine several conditions.

| Operator | Example | Meaning |
|-----------|-----------|--------------|
| `and`     | `x > 5 and y < 10` | both conditions must be True |
| `or`      | `x > 5 or y < 10`  | at least one condition must be True |
| `not`     | `not(x > 5)`       | returns the opposite (True → False, False → True) |

Example:
```python
x = 7
y = 12

print(x > 5 and y < 15)  # True
print(x > 10 or y > 10)  # True
print(not(x == 7))       # False
```

---

## [1] Practical exercise #1

**Task:**  
Have the user enter their age from the keyboard and check:
1. whether they are an adult (18 or over);
2. whether they belong to the "18–65" group;
3. whether they are a pensioner (over 65).

**Code:**
```python
age = int(input("Enter your age: "))

# adulthood
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

# age group
if age >= 18 and age <= 65:
    print("You belong to the group: 18–65")
elif age > 65:
    print("You are a pensioner.")
else:
    print("You are under 18.")
```

---

## Discussion and analysis
- The `if` condition checks a comparison.  
- `and` checks two conditions at once.  
- `elif` lets us add an extra condition.  
- The result depends on the age the user enters.  

**Examples:**  
```
Enter your age: 15
You are a minor.
You are under 18.

Enter your age: 30
You are an adult.
You belong to the group: 18–65

Enter your age: 70
You are an adult.
You are a pensioner.
```
