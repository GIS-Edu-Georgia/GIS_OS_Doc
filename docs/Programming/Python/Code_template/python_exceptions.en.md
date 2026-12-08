# 🛡️ Errors and exception handling in Python

## 📑 Contents
1. [Introduction](#introduction)
2. [Types of errors](#types_of_errors)
3. [Try-Except](#try-except)
4. [Else and Finally](#else_and_finally)
5. [With-As Statement](#with-as_statement)
6. [Custom exceptions](#custom_exceptions)
7. [Practical tasks](#practical_tasks)

---

## 🔰 Introduction

**Exception handling** is a mechanism that lets us deal with errors that arise while a program runs, so that the program does not stop abruptly.

### 🎯 Why does this matter?

✅ **Program stability** - avoid sudden stops  
✅ **User experience** - give clear messages  
✅ **Debugging** - find and fix errors  
✅ **Resource management** - files and connections get closed properly

---

## ⚠️ Types of errors

In Python, errors fall into three main categories:

### 1️⃣ Syntax errors

The code is written incorrectly and the program does not run at all.

```python
# ❌ invalid syntax
if x > 5
    print("x is big")  # the : is missing

# ❌ missing quotes
print(Hello World)

# ❌ wrong indentation
def my_func():
print("test")
```

### 2️⃣ Runtime errors / exceptions

The code is written correctly, but an error occurs while it runs.

```python
# ❌ ZeroDivisionError
result = 10 / 0

# ❌ TypeError
number = "10" + 5

# ❌ IndexError
my_list = [1, 2, 3]
print(my_list[10])

# ❌ KeyError
my_dict = {"name": "Ana"}
print(my_dict["age"])

# ❌ FileNotFoundError
file = open("missing_file.txt")
```

### 3️⃣ Logical errors

The program runs, but gives a wrong result.

```python
# the program runs, but the logic is wrong
def calculate_average(numbers):
    return sum(numbers) / len(numbers) + 1  # ❌ the +1 is wrong
```

---

## 🔧 The main exception types

| Exception | Description | Example |
|-----------|--------|----------|
| **SyntaxError** | a syntax error | `if x > 5` (: missing) |
| **ZeroDivisionError** | division by zero | `10 / 0` |
| **TypeError** | wrong type | `"hello" + 5` |
| **ValueError** | wrong value | `int("abc")` |
| **IndexError** | index out of range | `list[100]` |
| **KeyError** | the key does not exist | `dict["missing_key"]` |
| **NameError** | the variable does not exist | `print(x)` (x is not defined) |
| **FileNotFoundError** | the file was not found | `open("nonexistent.txt")` |
| **AttributeError** | the object has no such attribute | `"hello".append()` |
| **ImportError** | the module could not be imported | `import nonexistent_module` |

---

## 🛠️ Try-Except

### 📌 Basic structure

```python
try:
    # code that may raise an error
    risky_code()
except:
    # what happens if there is an error
    print("An error occurred!")
```

### 💡 A simple example

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(f"Result: {result}")
except:
    print("Something is wrong!")
```

---

### 🎯 Catching specific exceptions

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(f"Result: {result}")
    
except ValueError:
    print("❌ Enter a number, not text!")
    
except ZeroDivisionError:
    print("❌ Division by zero is not possible!")
    
except Exception as e:
    print(f"❌ Unknown error: {e}")
```

### 📋 Getting information about the error

```python
try:
    x = 10 / 0
except ZeroDivisionError as error:
    print(f"Error: {error}")
    print(f"Error type: {type(error).__name__}")
```

---

### 🔗 Catching several exceptions at once

```python
# method 1: separate excepts
try:
    # risky code
    pass
except ValueError:
    print("Value Error!")
except TypeError:
    print("Type Error!")
except KeyError:
    print("Key Error!")

# method 2: in one except (a tuple)
try:
    # risky code
    pass
except (ValueError, TypeError, KeyError):
    print("One of these errors occurred!")

# method 3: specific + general
try:
    # risky code
    pass
except ValueError:
    print("ValueError!")
except Exception as e:
    print(f"Another error: {e}")
```

---

## 🔄 Else and Finally

### 📌 The full structure

```python
try:
    # code that may raise an error
    risky_code()
    
except SomeException:
    # if an error occurred
    handle_error()
    
else:
    # if no error occurred
    success_code()
    
finally:
    # always runs (whether there was an error or not)
    cleanup_code()
```

---

### 💡 Else - on success

The `else` block runs only if no error occurred in the `try` block.

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    
except ValueError:
    print("❌ Invalid format!")
    
except ZeroDivisionError:
    print("❌ Division by zero is not allowed!")
    
else:
    # this runs only on success
    print(f"✅ Result: {result}")
    print("✅ The operation completed successfully!")
```

---

### 🔒 Finally - cleanup code

The `finally` block **always** runs, whether an error occurred or not.

```python
try:
    file = open("data.txt", "r")
    content = file.read()
    print(content)
    
except FileNotFoundError:
    print("❌ The file was not found!")
    
finally:
    # this code always runs
    try:
        file.close()
        print("✅ The file was closed")
    except:
        print("ℹ️ The file is already closed or does not exist")
```

---

### 🎯 A complete example - all the blocks

```python
def safe_divide(a, b):
    """Safe division with detailed logging"""
    
    try:
        print(f"🔄 Trying to divide {a} / {b}")
        result = a / b
        
    except ZeroDivisionError:
        print("❌ Error: division by zero!")
        return None
        
    except TypeError:
        print("❌ Error: wrong type!")
        return None
        
    else:
        print("✅ The division succeeded")
        return result
        
    finally:
        print("🏁 Operation finished\n")

# tests
print(safe_divide(10, 2))      # ✅ works
print(safe_divide(10, 0))      # ❌ ZeroDivisionError
print(safe_divide("10", 2))    # ❌ TypeError
```

**Output:**
```
🔄 Trying to divide 10 / 2
✅ The division succeeded
🏁 Operation finished

5.0

🔄 Trying to divide 10 / 0
❌ Error: division by zero!
🏁 Operation finished

None
```

---

## 📁 With-As Statement

### 📌 What is with-as?

The `with` statement automatically ensures that resources (files, connections, etc.) are managed correctly.

### 🔑 Main advantages:

✅ closes the file automatically  
✅ works even when an error occurs  
✅ cleaner and more readable code  
✅ no `finally` block needed

---

### 📖 Working with files - old vs new

#### ❌ The old way (try-finally)

```python
# complex and long
try:
    file = open("data.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("The file was not found")
finally:
    try:
        file.close()
    except:
        pass
```

#### ✅ The new way (with-as)

```python
# simple and safe
try:
    with open("data.txt", "r") as file:
        content = file.read()
        print(content)
    # the file was closed automatically!
except FileNotFoundError:
    print("The file was not found")
```

---

### 💡 With-as - practical examples

#### 1️⃣ Reading a file

```python
# reading a text file
try:
    with open("students.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())
except FileNotFoundError:
    print("❌ The file students.txt was not found")
```

#### 2️⃣ Writing to a file

```python
# creating a new file and writing to it
try:
    with open("output.txt", "w", encoding="utf-8") as file:
        file.write("Hello, world!\n")
        file.write("Writing to a file with Python\n")
    print("✅ The file was written successfully")
except IOError as e:
    print(f"❌ Error writing the file: {e}")
```

#### 3️⃣ Appending to a file

```python
# adding information to an existing file
try:
    with open("log.txt", "a", encoding="utf-8") as file:
        file.write("New log entry: operation completed\n")
    print("✅ Log entry added")
except Exception as e:
    print(f"❌ Error: {e}")
```

#### 4️⃣ Two files at once

```python
# copying from one file to another
try:
    with open("source.txt", "r") as source, \
         open("destination.txt", "w") as dest:
        
        content = source.read()
        dest.write(content)
        
    print("✅ The file was copied")
    
except FileNotFoundError:
    print("❌ The source file was not found")
except IOError as e:
    print(f"❌ I/O error: {e}")
```

#### 5️⃣ Working with JSON files

```python
import json

# reading JSON
try:
    with open("data.json", "r", encoding="utf-8") as file:
        data = json.load(file)
        print(f"Data: {data}")
except FileNotFoundError:
    print("❌ The JSON file was not found")
except json.JSONDecodeError:
    print("❌ Invalid JSON format")

# writing JSON
student = {
    "name": "Ana",
    "age": 20,
    "grades": [95, 88, 92]
}

try:
    with open("student.json", "w", encoding="utf-8") as file:
        json.dump(student, file, ensure_ascii=False, indent=4)
    print("✅ The JSON file was created")
except Exception as e:
    print(f"❌ Error: {e}")
```

---

### 🎯 With-as with other resources

```python
# a database connection
import sqlite3

try:
    with sqlite3.connect("database.db") as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users")
        results = cursor.fetchall()
        # the connection is handled automatically
except sqlite3.Error as e:
    print(f"❌ Database error: {e}")

# an HTTP request
import requests

try:
    with requests.get("https://api.example.com") as response:
        data = response.json()
        print(data)
except requests.RequestException as e:
    print(f"❌ Request error: {e}")
```

---

## 🚀 Raise - generating an error

### 📌 What does raise mean?

`raise` lets us "throw" an error ourselves.

```python
def check_age(age):
    if age < 0:
        raise ValueError("❌ Age cannot be negative!")
    if age > 150:
        raise ValueError("❌ Age is too large!")
    return f"✅ The age is valid: {age}"

# test
try:
    print(check_age(25))   # ✅ works
    print(check_age(-5))   # ❌ ValueError
except ValueError as e:
    print(e)
```

---

### 🔄 Re-raise - passing the error on

```python
def process_data(data):
    try:
        result = 100 / data
        return result
    except ZeroDivisionError as e:
        print("⚠️ Logging the error...")
        raise  # pass the error up

# usage
try:
    process_data(0)
except ZeroDivisionError:
    print("❌ Caught the error in the main code!")
```

---

## 🎨 Custom exceptions

### 📌 Why do we need them?

When Python's standard exceptions are not enough.

```python
# creating your own exception
class NegativeNumberError(Exception):
    """Error for a negative number"""
    pass

class TooLargeNumberError(Exception):
    """Error for a number that is too large"""
    def __init__(self, number, max_value):
        self.number = number
        self.max_value = max_value
        super().__init__(f"The number {number} exceeds the maximum {max_value}")

# usage
def validate_score(score):
    if score < 0:
        raise NegativeNumberError("The score cannot be negative!")
    if score > 100:
        raise TooLargeNumberError(score, 100)
    return f"✅ Score: {score}"

# test
try:
    print(validate_score(95))   # ✅
    print(validate_score(150))  # ❌
except NegativeNumberError as e:
    print(f"❌ {e}")
except TooLargeNumberError as e:
    print(f"❌ {e}")
    print(f"   Given: {e.number}, maximum: {e.max_value}")
```

---

### 🏗️ The exception hierarchy

```python
class ValidationError(Exception):
    """A general validation error"""
    pass

class EmailValidationError(ValidationError):
    """An email validation error"""
    pass

class PhoneValidationError(ValidationError):
    """A phone number validation error"""
    pass

# usage
def validate_email(email):
    if "@" not in email:
        raise EmailValidationError(f"Invalid email: {email}")

def validate_phone(phone):
    if not phone.isdigit():
        raise PhoneValidationError(f"Invalid phone number: {phone}")

# catching
try:
    validate_email("invalid_email")
except ValidationError as e:  # catches every ValidationError
    print(f"❌ Validation error: {e}")
```

---

## 🎯 Best practices

### ✅ What to do

```python
# 1. catch specific exceptions
try:
    value = int(input("Number: "))
except ValueError:  # ✅ specific
    print("Invalid format")

# 2. use with-as for files
with open("data.txt") as file:  # ✅ closed automatically
    content = file.read()

# 3. short try blocks
try:
    risky_operation()  # ✅ only the risky code
except Exception:
    handle_error()

# 4. logging
import logging
try:
    risky_code()
except Exception as e:
    logging.error(f"Error: {e}")  # ✅ log the error
```

---

### ❌ What not to do

```python
# 1. a bare except
try:
    something()
except:  # ❌ far too general
    pass

# 2. except Exception as e and then ignoring it
try:
    something()
except Exception as e:  # ❌ we catch it but do nothing
    pass

# 3. lots of code inside try
try:  # ❌ a try that is too long
    code1()
    code2()
    code3()
    # ... 50 lines
except:
    pass

# 4. hiding everything
try:
    important_operation()
except:  # ❌ the error vanished; we do not know what happened
    print("Something went wrong")
```

---

## 🧩 Practical tasks

### 📝 Tasks (1-30)

#### A. Basic try-except (1-10)

1. **Simple protection**: write a program that asks for a number and catches ValueError
2. **Division**: write a function that divides two numbers and catches ZeroDivisionError
3. **List index**: take an element from a list with try-except (IndexError)
4. **Dictionary key**: get a value from a dictionary with try-except (KeyError)
5. **Type conversion**: convert str → int, catching the error
6. **Multiple exceptions**: code that catches ValueError and TypeError
7. **Exception info**: print the error's type and message
8. **Safe input**: create a function safe_input that repeats until the user enters a valid number
9. **Calculator**: a safe calculator that catches every possible error
10. **List access**: a function that catches IndexError and returns None

#### B. Else and finally (11-15)

11. **Using else**: use the try-except-else structure with a success message
12. **Cleanup with finally**: use finally to make sure the code ran
13. **File + finally**: read a file, closing it in a finally block
14. **The complete structure**: use try-except-else-finally together
15. **Resource management**: simulate opening and closing a resource

#### C. The with-as statement (16-20)

16. **Reading a file**: read a file with with-as
17. **Writing a file**: write data to a file with with-as
18. **Multiple files**: read one file and write to another
19. **Reading JSON**: read a JSON file with with-as and try-except
20. **Writing JSON**: create a dictionary and write it as a JSON file

#### D. Raise and custom exceptions (21-25)

21. **Raising ValueError**: a function that uses raise to throw ValueError for invalid input
22. **Age validator**: an age validator that raises an error for a negative number
23. **Custom exception**: create a NegativeNumberError exception
24. **Password validator**: create WeakPasswordError and use it for validation
25. **Re-raise**: write code that catches an error, logs it and raises it again


```python
# 1. simple protection
try:
    number = int(input("Enter a number: "))
    print(f"You entered: {number}")
except ValueError:
    print("❌ That is not a number!")

# 2. safe division
def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("❌ Division by zero is not possible!")
        return None

print(safe_divide(10, 2))  # 5.0
print(safe_divide(10, 0))  # None

# 3. list index
def get_list_item(lst, index):
    try:
        return lst[index]
    except IndexError:
        print(f"❌ Index {index} is out of range!")
        return None

my_list = [1, 2, 3]
print(get_list_item(my_list, 1))   # 2
print(get_list_item(my_list, 10))  # None

# 4. dictionary key
def get_dict_value(dictionary, key):
    try:
        return dictionary[key]
    except KeyError:
        print(f"❌ Key '{key}' does not exist!")
        return None

student = {"name": "Ana", "age": 20}
print(get_dict_value(student, "name"))   # "Ana"
print(get_dict_value(student, "grade"))  # None

# 5. type conversion
def safe_int_convert(value):
    try:
        return int(value)
    except ValueError:
        print(f"❌ '{value}' could not be converted to a number!")
        return None

print(safe_int_convert("123"))   # 123
print(safe_int_convert("abc"))   # None

# 6. multiple exceptions
def process_input(value, divisor):
    try:
        number = int(value)
        result = 100 / number
        return result
    except ValueError:
        print("❌ ValueError: invalid format!")
    except ZeroDivisionError:
        print("❌ ZeroDivisionError: division by zero!")
    except TypeError:
        print("❌ TypeError: wrong type!")
    return None

# 7. exception info
def show_exception_info():
    try:
        x = 10 / 0
    except Exception as e:
        print(f"Error type: {type(e).__name__}")
        print(f"Message: {e}")

show_exception_info()

# 8. safe input
def safe_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("❌ Enter a number only! Try again.")

# usage:
# age = safe_input("Your age: ")

# 9. a safe calculator
def calculator():
    try:
        num1 = float(input("First number: "))
        operator = input("Operator (+, -, *, /): ")
        num2 = float(input("Second number: "))
        
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            result = num1 / num2
        else:
            print("❌ Invalid operator!")
            return
        
        print(f"✅ Result: {result}")
        
    except ValueError:
        print("❌ Enter numbers!")
    except ZeroDivisionError:
        print("❌ Division by zero is not possible!")

# 10. safe list access
def safe_list_access(lst, index):
    try:
        return lst[index]
    except IndexError:
        return None
    except TypeError:
        print("❌ The index must be an integer!")
        return None

numbers = [10, 20, 30]
print(safe_list_access(numbers, 1))    # 20
print(safe_list_access(numbers, 10))   # None


# B. Else and finally (11-15)


# 11. using else
def divide_with_success(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("❌ Division by zero!")
    else:
        print(f"✅ Divided successfully: {result}")
        return result
    return None

divide_with_success(10, 2)  # ✅ Divided successfully: 5.0
divide_with_success(10, 0)  # ❌ Division by zero!

# 12. cleanup with finally
def process_with_cleanup():
    try:
        print("🔄 Processing starts...")
        result = 10 / 2
        print(f"✅ Result: {result}")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        print("🧹 Cleanup finished")

process_with_cleanup()

# 13. file + finally
def read_file_with_finally(filename):
    file = None
    try:
        file = open(filename, "r", encoding="utf-8")
        content = file.read()
        print(content)
    except FileNotFoundError:
        print(f"❌ The file {filename} was not found!")
    finally:
        if file:
            file.close()
            print("✅ The file was closed")

# 14. the complete structure
def complete_example(filename):
    try:
        with open(filename, "r") as file:
            data = file.read()
            number = int(data)
    except FileNotFoundError:
        print("❌ The file was not found!")
    except ValueError:
        print("❌ The file does not contain a number!")
    else:
        print(f"✅ Successfully read the number: {number}")
    finally:
        print("🏁 Operation finished")

# 15. simulating resource management
class Resource:
    def __init__(self, name):
        self.name = name
        self.is_open = False
    
    def open(self):
        print(f"🔓 {self.name} opened")
        self.is_open = True
    
    def close(self):
        print(f"🔒 {self.name} closed")
        self.is_open = False

def use_resource():
    resource = Resource("Database Connection")
    try:
        resource.open()
        # some operations
        print("💾 Working with the resource...")
    finally:
        resource.close()

use_resource()

# C. The with-as statement (16-20)

# 16. reading a file
try:
    with open("data.txt", "r", encoding="utf-8") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("❌ The file was not found!")

# 17. writing a file
data = "Hello Python!\nThis is a test."

try:
    with open("output.txt", "w", encoding="utf-8") as file:
        file.write(data)
    print("✅ The file was written successfully!")
except IOError as e:
    print(f"❌ Write error: {e}")

# 18. multiple files - copying
try:
    with open("source.txt", "r", encoding="utf-8") as source:
        with open("destination.txt", "w", encoding="utf-8") as dest:
            content = source.read()
            dest.write(content)
    print("✅ The file was copied!")
except FileNotFoundError:
    print("❌ The source file was not found!")
except IOError as e:
    print(f"❌ I/O error: {e}")

# 19. reading JSON
import json

try:
    with open("config.json", "r", encoding="utf-8") as file:
        config = json.load(file)
        print(f"✅ Configuration: {config}")
except FileNotFoundError:
    print("❌ config.json was not found!")
except json.JSONDecodeError:
    print("❌ Invalid JSON format!")

# 20. writing JSON
student_data = {
    "name": "Giorgi",
    "age": 21,
    "grades": [95, 88, 92],
    "faculty": "Computer Science"
}

try:
    with open("student.json", "w", encoding="utf-8") as file:
        json.dump(student_data, file, ensure_ascii=False, indent=4)
    print("✅ The JSON file was created!")
except IOError as e:
    print(f"❌ Error: {e}")


# D. Raise and custom exceptions (21-25)

# 21. raising ValueError
def validate_positive(number):
    if number < 0:
        raise ValueError("The number must be positive!")
    return number

try:
    print(validate_positive(10))   # ✅ 10
    print(validate_positive(-5))   # ❌ ValueError
except ValueError as e:
    print(f"❌ {e}")

# 22. age validator
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age is too large!")
    if not isinstance(age, int):
        raise TypeError("Age must be an integer!")
    return f"✅ The age is valid: {age}"

try:
    print(validate_age(25))    # ✅
    print(validate_age(-5))    # ❌
except (ValueError, TypeError) as e:
    print(f"❌ {e}")

# 23. custom exception
class NegativeNumberError(Exception):
    """Error for a negative number"""
    pass

def check_positive(number):
    if number < 0:
        raise NegativeNumberError(f"The number {number} is negative!")
    return number

try:
    check_positive(10)   # ✅
    check_positive(-5)   # ❌
except NegativeNumberError as e:
    print(f"❌ {e}")

# 24. password validator
class WeakPasswordError(Exception):
    """A weak password error"""
    def __init__(self, message, issues):
        super().__init__(message)
        self.issues = issues

def validate_password(password):
    issues = []
    
    if len(password) < 8:
        issues.append("The password must be at least 8 characters")
    if not any(c.isupper() for c in password):
        issues.append("The password must contain an upper-case letter")
    if not any(c.isdigit() for c in password):
        issues.append("The password must contain a digit")
    
    if issues:
        raise WeakPasswordError("The password is too weak!", issues)
    
    return "✅ The password is strong!"

try:
    print(validate_password("MyPass123"))  # ✅
    print(validate_password("weak"))       # ❌
except WeakPasswordError as e:
    print(f"❌ {e}")
    print("Problems:")
    for issue in e.issues:
        print(f"  - {issue}")

# 25. re-raise
def process_data(data):
    try:
        result = 100 / data
        return result
    except ZeroDivisionError as e:
        print("⚠️ Logging the error to the database...")
        # this is where it could be written to a database
        raise  # pass the error on

try:
    process_data(0)
except ZeroDivisionError:
    print("❌ Caught the error in the main program!")

```

# 🎯 Summary

## 💡 When to use what

| Situation | Solution |
|---------|-------------|
| Working with files | `with open() as file:` |
| User input | `try-except ValueError` |
| Data validation | `raise ValueError` / custom exceptions |
| Cleaning up resources | a `finally` block |
| Success logic | an `else` block |
| A complex system | custom exceptions |

---

## 📚 Additional resources

- **Python Official Docs** – Errors and Exceptions  
- **Real Python** – Exception Handling  
- **Real Python** – Context Managers  
- **PEP 8** – Exception Naming  

---

## 🚀
**Remember:** a good programmer is not someone who never makes mistakes, but someone who handles them properly!
