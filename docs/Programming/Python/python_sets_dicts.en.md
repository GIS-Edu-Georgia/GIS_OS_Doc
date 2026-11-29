# Other data structures in Python

## Set
A **set** is a collection of unique elements (it contains no duplicates).

```python
fruits = {"apple", "banana", "cherry", "apple"}
print(fruits)   # {'apple', 'banana', 'cherry'}
```

### Basic operations
```python
fruits.add("orange")       # add a new element
fruits.remove("banana")    # remove an element
print("apple" in fruits)   # membership check
```

### Union and intersection of sets
```python
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)   # union → {1, 2, 3, 4, 5}
print(a & b)   # intersection → {3}
print(a - b)   # difference → {1, 2}
```

---

## Dictionary
A **dictionary** stores key–value pairs.

```python
student = {
    "name": "Giorgi",
    "age": 21,
    "major": "Computer Science"
}

print(student["name"])   # Giorgi
```

### Basic operations
```python
student["age"] = 22              # change a value
student["grade"] = "A"           # add a new pair
del student["major"]             # delete a pair

print(student.keys())            # list of keys
print(student.values())          # list of values
print(student.items())           # pairs
```

---

## [1] Practical exercise #3

**Task:**  
Write a program that:  
1. gets 3 different cities and their populations from the user;  
2. stores the data in a **dictionary**;  
3. prints the names of all the cities;  
4. prints the largest population;  
5. removes one city from the dictionary.  

**Code:**
```python
# an empty dictionary
cities = {}

# data entry
for i in range(3):
    name = input("Enter the city name: ")
    pop = int(input("Enter the population: "))
    cities[name] = pop

print("All cities:", list(cities.keys()))
print("All populations:", list(cities.values()))

# find the maximum
max_city = max(cities, key=cities.get)
print("Largest city:", max_city, "-", cities[max_city])

# remove one
remove_city = input("Which city should I delete?: ")
if remove_city in cities:
    del cities[remove_city]
    print("Updated dictionary:", cities)
else:
    print("No such city exists.")
```

---

## Discussion and analysis
- A set (`set`) is useful when unique values need to be stored.  
- A dictionary (`dict`) gives fast access by key.  
- The exercise uses:
  - **input()** – to get data from the user;  
  - **dict** – for key:value pairs;  
  - **max() with key** – to find the largest value in a dictionary;  
  - **del** – to delete from a dictionary.

**Example output:**  
```
Enter the city name: Tbilisi
Enter the population: 1200000
Enter the city name: Batumi
Enter the population: 170000
Enter the city name: Kutaisi
Enter the population: 147000

All cities: ['Tbilisi', 'Batumi', 'Kutaisi']
All populations: [1200000, 170000, 147000]
Largest city: Tbilisi - 1200000
Which city should I delete?: Kutaisi
Updated dictionary: {'Tbilisi': 1200000, 'Batumi': 170000}
```
