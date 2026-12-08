# Lists and tuples in Python

## Lists
A list is a collection of data that stores elements in a defined order.  
Lists can contain elements of different types.

```python
# create a list
numbers = [1, 2, 3, 4, 5]
mixed = [1, "Hello", True, 3.14]
```

---

## Operations on lists

### Adding an element
```python
numbers = [1, 2, 3]
numbers.append(4)        # add at the end
numbers.insert(1, 10)    # add at an index
print(numbers)           # [1, 10, 2, 3, 4]
```

### Removing an element
```python
numbers = [1, 2, 3, 4]
numbers.remove(2)   # remove a specific value
print(numbers)      # [1, 3, 4]

numbers.pop()       # remove the last element
print(numbers)      # [1, 3]

del numbers[0]      # remove by index
print(numbers)      # [3]
```

### Sorting
```python
nums = [5, 2, 9, 1]
nums.sort()          # sort in ascending order
print(nums)          # [1, 2, 5, 9]

nums.sort(reverse=True)  # in descending order
print(nums)          # [9, 5, 2, 1]
```

---

## Multidimensional lists
A list can also contain other lists (e.g. a matrix).

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0][1])   # 2
print(matrix[2][2])   # 9
```

---

## The tuple data type
A **tuple** is similar to a list, but it is **immutable** (its elements cannot be changed).

```python
point = (10, 20)
print(point[0])   # 10

# trying to change it will raise an error:
# point[0] = 50   ❌
```

Tuples are often used when a fixed collection of data is needed.

---

## [1] Working with lists – discussion

- Lists are a flexible structure: they can hold data of different types, and can be changed, extended or shrunk.  
- They are often used for aggregating and processing data.  
- Multidimensional lists are used for working with matrices and tables.  
- A tuple is stable and immutable, which makes it more reliable in situations where data must not change.

**Example output:**  
```
numbers = [1, 2, 3]
append → [1, 2, 3, 4]
remove → [1, 3, 4]
sort → [1, 3, 4]
matrix[1][2] → 6
```
