# Strings in Python

## Strings and string functions
A string is a sequence of characters, which can be created with single or double quotes.

```python
s1 = 'Hello'
s2 = "World"
print(s1, s2)
```

Basic string operations:
```python
text = "Python"
print(len(text))     # length
print(text.upper())  # to upper case
print(text.lower())  # to lower case
print(text.title())  # title case
```

---

## String formatting
Variables can be inserted into strings.

```python
name = "Anna"
age = 20

# f-string formatting
print(f"I am {name}, {age} years old.")

# the format() method
print("I am {}, {} years old.".format(name, age))
```

---

## Searching and replacing in strings

```python
text = "I love Python programming"

print(text.find("Python"))     # returns the position (7)
print(text.startswith("I"))    # does it start with "I"? (True)
print(text.endswith("ing"))    # does it end with "ing"? (True)

print(text.replace("Python", "Java"))  # replacement
```

---

## [1] String operations – Practical exercise #4

**Task:**  
Have the user enter a first name and a surname:  
1. Print the first name in upper case.  
2. Print the surname in lower case.  
3. Check whether the first name starts with the letter "A".  
4. Replace every "a" in the surname with "*".

**Code:**
```python
full_name = input("Enter your first name and surname: ")

# split into first name and surname
name, surname = full_name.split()

print("First name in upper case:", name.upper())
print("Surname in lower case:", surname.lower())

print("Does the first name start with 'A'?", name.startswith("A"))

print("Surname with replacement:", surname.replace("a", "*"))
```

---

## Discussion
- `upper()` and `lower()` are used to change letter case.  
- `startswith()` checks whether a string starts with a given character.  
- `replace()` replaces every matching character with another one.  
- String processing is one of the most common operations in Python, especially when working with text data.

**Example output:**  
```
Enter your first name and surname: Anna Kvachantiradze
First name in upper case: ANNA
Surname in lower case: kvachantiradze
Does the first name start with 'A'? True
Surname with replacement: Kv*ch*ntir*dze
```
