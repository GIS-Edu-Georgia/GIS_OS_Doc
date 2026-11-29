# 🧵 Topic: strings in Python

## 🔹 What is a string?
A **string** is a sequence of characters that we use to store text data.  
In Python, strings are written in quotes:

```python
text1 = "Hello"
text2 = 'Python'
text3 = """This is
a multi-line text."""
```

A string belongs to the **basic type** `str`.

---

## 🔹 Basic string operations

| Operation | Example | Result |
|-----------|-----------|--------|
| concatenation | `"Hi" + "Python"` | `"HiPython"` |
| repetition | `"Hi" * 3` | `"HiHiHi"` |
| accessing a character | `"Python"[0]` | `'P'` |
| length | `len("Python")` | `6` |
| slicing | `"Python"[1:4]` | `"yth"` |

---

## 🔹 Built-in string methods

### 🧩 Conversions
```python
text = "Python"
print(text.upper())     # upper case
print(text.lower())     # lower case
print(text.capitalize())# first letter upper case
print(text.title())     # first letter of each word upper case
print(text.swapcase())  # upper → lower, lower → upper
```

### 🧩 Removing whitespace
```python
text = "   Hello World!   "
print(text.strip())   # removes whitespace from both ends
print(text.lstrip())  # from the left
print(text.rstrip())  # from the right
```

### 🧩 Searching and replacing
```python
text = "I love Python"
print(text.find("love"))     # returns the index 2
print(text.replace("Python", "GIS"))  # "I love GIS"
print("Python" in text)      # True
print("Java" not in text)    # True
```

---

## 🔹 String formatting

Python has several ways to format text:

### 1️⃣ f-string (recommended)
```python
name = "Anna"
age = 21
print(f"My name is {name}, I am {age} years old.")
```

### 2️⃣ The `format()` method
```python
text = "My name is {} and I am {} years old.".format("Anna", 21)
```

### 3️⃣ %-formatting (old style)
```python
name = "Anna"
age = 21
print("My name is %s and I am %d years old." % (name, age))
```

---

## 🔹 Converting strings to lists and back

```python
text = "apple,banana,orange"
fruits = text.split(",")   # ['apple', 'banana', 'orange']

joined = "-".join(fruits)  # 'apple-banana-orange'
```

---

## 🔹 A short table of useful methods

| Method | Description | Example |
|---------|---------|-----------|
| `.upper()` | convert to upper case | `"hi".upper()` → `"HI"` |
| `.lower()` | to lower case | `"HI".lower()` → `"hi"` |
| `.title()` | title case | `"hello world".title()` |
| `.strip()` | remove whitespace | `"  hi ".strip()` |
| `.replace(a, b)` | replace | `"hi".replace("h","H")` |
| `.find(x)` | index of the match | `"Python".find("th")` |
| `.count(x)` | how many times x occurs | `"banana".count("a")` |
| `.startswith(x)` | does it start with | `"hello".startswith("he")` |
| `.endswith(x)` | does it end with | `"file.txt".endswith(".txt")` |

---

## 💡 Examples

### Example 1
```python
text = "python programming"
print(len(text))
print(text.upper())
print(text.count("p"))
```

### Example 2
```python
name = "Nino"
print(f"Hello, {name}! Welcome to Python.")
```

### Example 3
```python
sentence = "I love programming in Python"
if "Python" in sentence:
    print("🎯 The word Python was found in the string")
```

---

## 🧠 Exercises (20 tasks)

### Easy level (1–10)
1. Enter a string and print its length.  
2. Print the first and last characters of a string.  
3. Convert the text entered by the user to upper case.  
4. Have the user enter two words — join them into one string.  
5. Check whether a string contains the word `"Python"`.  
6. Have the user enter a text and count how many `"a"`s it contains.  
7. Print the middle character of a string.  
8. Remove the whitespace before and after a string.  
9. Check whether a string starts with `"Hello"`.  
10. Print the characters of a string in reverse.

### Medium difficulty (11–20)
11. Have the user enter a sentence — count how many words it has.  
12. Have the user enter a string — replace every `" "` with `"_"`.  
13. Remove the first three and the last two characters from a text.  
14. Check whether a string is a palindrome (reads the same forwards and backwards).  
15. Create a function that takes a string and returns `"short"` or `"long"` depending on its length.  
16. Have the user enter a name and an age — print them formatted with an f-string.  
17. Remove every `"?"` character from a string.  
18. Count how many vowels (a, e, i, o, u) there are in a text.  
19. Enter a text and print only the words that start with a capital letter.  
20. Write a function that takes two strings, compares their lengths and returns the longer one.

---

## 🔚 Summary

Strings are one of the most important data types in Python.  
With them we can do:
- character access and slicing  
- formatting  
- searching and replacing  
- a wide range of methods for processing text  

👉 To work through the topic well, it is recommended to run and test every variant of the tasks.

---




```python
# string length
text = input("Enter a string: ")
print("Length:", len(text))

```

```python
# first and last character
text = input("Enter a string: ")
print("First:", text[0])
print("Last:", text[-1])
```

 
```python
# text to upper case
text = input("Enter a text: ")
print(text.upper())
```

```python
# joining two words
a = input("First word: ")
b = input("Second word: ")
print(a + " " + b)
```

```python
# does it contain "Python"
text = input("Enter a text: ")
if "Python" in text:
    print("Contains the word Python")
else:
    print("Does not contain it")

```


```python
# count how many "a"s are in the text
text = input("Enter a text: ")
print("Number of 'a' characters:", text.count("a"))
```

```python
# the middle character
text = input("Enter a string: ")
mid = len(text) // 2
print("Middle character:", text[mid])
```

```python
# removing whitespace
text = input("Enter a string: ")
print(text.strip())
```

```python
# does it start with "Hello"
text = input("Enter a string: ")
print(text.startswith("Hello"))
```

```python
# the string reversed
text = input("Enter a string: ")
print(text[::-1])
```



```python
# number of words in a sentence
sentence = input("Enter a sentence: ")
words = sentence.split()
print("Number of words:", len(words))
```


```python
# replace every space with "_"
text = input("Enter a string: ")
print(text.replace(" ", "_"))
```

```python
# remove the first three and the last two characters
text = input("Enter a string: ")
print(text[3:-2])
```

```python
# palindrome check
text = input("Enter a string: ")
if text == text[::-1]:
    print("It is a palindrome ✅")
else:
    print("It is not a palindrome ❌")

```


```python
# function — short or long
def check_length(s):
    if len(s) < 5:
        return "short"
    else:
        return "long"

text = input("Enter a string: ")
print(check_length(text))

```

```python
# formatted printing with an f-string
name = input("Enter a name: ")
age = input("Enter an age: ")
print(f"{name} is {age} years old.")
```

```python
# remove every "?"
text = input("Enter a text: ")
print(text.replace("?", ""))
```

```python
# number of vowels
text = input("Enter a text: ")
vowels = "aeiouAEIOU"
count = sum(1 for ch in text if ch in vowels)
print("Number of vowels:", count)
```

 
```python
# only the words starting with a capital letter
text = input("Enter a text: ")
words = text.split()
for w in words:
    if w[0].isupper():
        print(w)
```


```python
# return the longer string
def longer(a, b):
    if len(a) > len(b):
        return a
    elif len(b) > len(a):
        return b
    else:
        return "The lengths are equal"

x = input("First string: ")
y = input("Second string: ")
print("Longer string:", longer(x, y))

```


Task 1: write a function that takes a string and returns its length. <br>
Task 2: write a function that converts a string to upper case. <br>
Task 3: write a program that asks the user for their name and prints a greeting: "Hello, [name]!" <br>
Task 4: write a function that checks whether a string starts with a particular word. <br>
Task 5: write a function that replaces every space in a string with an underscore. <br>
Task 6: write a program that counts how many times a particular character occurs in a string. <br>
Task 7: write a function that reverses a string (creates the opposite order). <br>
Task 8: write a program that splits a sentence into words and prints each word on its own line. <br>
Task 9: write a function that checks whether a string is empty (apart from spaces). <br>
Task 10: write a program that removes every space from a string. <br>
Task 11: write a function that checks whether a string is a palindrome (reads the same in both directions), e.g. "aba", "noon". <br>
Task 12: write a function that makes every word in a string start with a capital letter (title case). <br>
Task 13: write a program that counts the vowels in a string (a, e, i, o, u). <br>
Task 14: write a function that replaces the first N occurrences of a particular word in a string. <br>
Task 15: write a program that takes a full name from the user and returns the initials, e.g. "Giorgi Gelashvili" -> "G.G." <br>
Task 16: write a function that checks whether a string contains only digits. <br>
Task 17: write a program that converts every second character of a string to upper case. <br>
Task 18: write a function that counts the words in a string (separated by spaces). <br>
Task 19: write a program that converts a phone number (e.g. "555123456") into a formatted form: "555-12-34-56". <br>
Task 20: write a function that checks whether two strings are anagrams (contain the same letters in a different order), e.g. "listen" and "silent". <br>


---

```python
def string_length(s):
  """Returns the length of a string."""
  return len(s)

# example
print(string_length("hello")) # 5
```

```python
def to_uppercase(s):
  """Converts a string to upper case."""
  return s.upper()

# example
print(to_uppercase("hello")) # HELLO
```
```python
# program
name = input("Please enter your name: ")
print(f"Hello, {name}!")

# example: if we enter "Mariam", it prints "Hello, Mariam!"
```
```python
def starts_with_word(s, prefix):
  """Checks whether a string starts with the given prefix."""
  return s.startswith(prefix)

# example
print(starts_with_word("Python is great", "Python")) # True
print(starts_with_word("Python is great", "Java")) # False
```

```python
def replace_spaces_with_underscore(s):
  """Replaces every space in a string with an underscore."""
  return s.replace(' ', '_')

# example
print(replace_spaces_with_underscore("this is an example string")) # this_is_an_example_string
```


```python
# program (more practical as a function)
def count_char_occurrence(s, char):
  """Counts how many times a character occurs in a string."""
  return s.count(char)

# example
text = "banana"
char_to_count = 'a'
print(f"The character '{char_to_count}' occurs {count_char_occurrence(text, char_to_count)} times in the string '{text}'.") # 3
```

```python
def reverse_string(s):
  """Reverses a string."""
  return s[::-1] # uses Python's 'slice' syntax

# example
print(reverse_string("ABCDE")) # EDCBA
```


```python
# program
sentence = "Python is a very powerful language"
words = sentence.split() # splits into words on spaces

print("The words on separate lines:")
for word in words:
  print(word)

# result:
# Python
# is
# a
# very
# powerful
# language
```

```python
def is_effectively_empty(s):
  """Checks whether a string is empty or contains only spaces."""
  return not s.strip() # .strip() removes spaces from the start and the end

# example
print(is_effectively_empty("   ")) # True
print(is_effectively_empty("")) # True
print(is_effectively_empty("  text  ")) # False
```

```python
# program (as a function)
def remove_all_spaces(s):
  """Removes every space from a string."""
  return s.replace(' ', '')

# example
print(remove_all_spaces("here is a string")) # hereisastring
```

```python
def is_palindrome(s):
  """Checks whether a string is a palindrome."""
  # convert to lower case and remove spaces before comparing
  cleaned_s = s.lower().replace(' ', '')
  return cleaned_s == cleaned_s[::-1]

# example
print(is_palindrome("anna")) # True
print(is_palindrome("banana")) # False
print(is_palindrome("Race car")) # True

```

```python
def to_title_case(s):
  """Makes the first letter of every word upper case (title case)."""
  return s.title()

# example
print(to_title_case("this is an example")) # This Is An Example
print(to_title_case("hello world")) # Hello World
```

```python
# program (as a function)
def count_vowels(s):
  """Counts the English vowels in a string."""
  vowels = "aeiou"
  count = 0
  # convert to lower case so that both cases are counted
  for char in s.lower():
    if char in vowels:
      count += 1
  return count

# example
print(count_vowels("Hello World!")) # 3 (e, o, o)
print(count_vowels("Programmer")) # 3 (o, a, e)
```

```python
def replace_n_occurrences(s, old_word, new_word, n):
  """Replaces the first 'n' occurrences of 'old_word' with 'new_word'."""
  return s.replace(old_word, new_word, n)

# example
text = "red, blue, red, green, red"
new_text = replace_n_occurrences(text, "red", "yellow", 2)
print(new_text) # yellow, blue, yellow, green, red
```

```python
# program (as a function)
def get_initials(full_name):
  """Returns the initials of a name."""
  words = full_name.split()
  initials = [word[0].upper() + '.' for word in words]
  return "".join(initials)

# example
print(get_initials("Giorgi Gelashvili")) # G.G.
print(get_initials("John Smith")) # J.S.

```

```python
def contains_only_digits(s):
  """Checks whether a string contains only digits."""
  return s.isdigit()

# example
print(contains_only_digits("12345")) # True
print(contains_only_digits("123a45")) # False
print(contains_only_digits("")) # False (an empty string returns False)
```

```python

# program (as a function)
def capitalize_every_other_char(s):
  """Makes every second character upper case (index 1, 3, 5...)."""
  result = []
  for i, char in enumerate(s):
    if i % 2 != 0: # checks the characters with an odd index
      result.append(char.upper())
    else:
      result.append(char)
  return "".join(result)

# example
print(capitalize_every_other_char("abcdefg")) # aBcDeFg
print(capitalize_every_other_char("hello")) # hElLo

```

```python

def count_words(s):
  """Counts the words in a string."""
  words = s.split()
  return len(words)

# example
print(count_words("this sentence has five words")) # 5
print(count_words("one")) # 1
print(count_words("  starting  with spaces  ")) # 3
```

```python

# program (as a function)
def format_phone_number(number_str):
  """Formats a phone number as 'XXX-XX-XX-XX' (for a 9-digit number)."""
  # remove every non-digit character (if any)
  digits = "".join(filter(str.isdigit, number_str))
  
  if len(digits) == 9:
    return f"{digits[0:3]}-{digits[3:5]}-{digits[5:7]}-{digits[7:9]}"
  else:
    return "Invalid number length"

# example
print(format_phone_number("555123456")) # 555-12-34-56
print(format_phone_number("599-123-456")) # 599-12-34-56

```

```python

def are_anagrams(s1, s2):
  """Checks whether two strings are anagrams."""
  # remove spaces and convert to lower case
  cleaned_s1 = s1.lower().replace(' ', '')
  cleaned_s2 = s2.lower().replace(' ', '')
  
  # they are anagrams if their sorted characters are the same
  return sorted(cleaned_s1) == sorted(cleaned_s2)

# example
print(are_anagrams("listen", "silent")) # True
print(are_anagrams("Dormitory", "Dirty room")) # True
print(are_anagrams("Hello", "World")) # False

```
