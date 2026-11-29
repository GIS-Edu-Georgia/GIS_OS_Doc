# Iterators and containers in Python

## Introduction
**An iterable** – an object we can iterate over with a `for` loop (e.g. `list`, `tuple`, `dict`, `set`, `str`).  
**An iterator** – an object that keeps track of the current position and returns the next element with the `__next__()` method, until `StopIteration` is raised.

- Iterable → provides the `__iter__()` method, which returns an **iterator**
- Iterator → provides the `__iter__()` and `__next__()` methods

```python
nums = [10, 20, 30]       # iterable (a list)
it = iter(nums)           # get an iterator
print(next(it))           # 10
print(next(it))           # 20
print(next(it))           # 30
# next(it) will raise StopIteration
```

---

## Containers and sequences
A **container** is a type that holds other objects. The main groups:
- **Sequences:** `list`, `tuple`, `str`, `range`
- **Sets:** `set`, `frozenset`
- **Mappings (associative collections):** `dict`

Characteristics:
- Sequences have **indexing** and **order** (`list`, `tuple`, `str`).
- A `set` stores no duplicates, and the order of its elements is not defined.
- A `dict` stores **key→value** pairs (Python 3.7+ preserves insertion order).

```python
seq = [1, 2, 3]             # sequence
bag = {1, 2, 2, 3}          # set → {1, 2, 3}
mapping = {"a": 1, "b": 2}  # dict
```

---

## The iterable vs iterator protocol
```python
class CountDown:
    def __init__(self, start):
        self.current = start
    def __iter__(self):         # iterable → returns the iterator (itself)
        return self
    def __next__(self):         # iterator
        if self.current <= 0:
            raise StopIteration
        val = self.current
        self.current -= 1
        return val

for x in CountDown(3):          # 3, 2, 1
    print(x)
```

---

## Generators
A generator is a function that uses `yield` to create an iterator.  
It uses memory "lazily" – it returns elements on demand.

```python
def squares(n):
    for i in range(n):
        yield i * i

g = squares(4)        # generator
print(next(g))        # 0
print(list(g))        # [1, 4, 9]
```

### Generator expressions
```python
gexpr = (x*x for x in range(5))
print(next(gexpr))    # 0
print(sum(gexpr))     # 30 (the sum of the rest)
```

---

## Useful built-in iterators
- `enumerate(iterable, start=0)` – iteration with an index
- `zip(a, b, ...)` – parallel iteration
- `reversed(seq)` – reverse iteration (sequences only)
- `map(func, iterable)` – apply a function to every element
- `filter(func, iterable)` – filtering with a Boolean function

```python
names = ["Ana", "Gio", "Nino"]
for i, n in enumerate(names, start=1):
    print(i, n)

a = [1, 2, 3]
b = [10, 20, 30]
print(list(zip(a, b)))           # [(1, 10), (2, 20), (3, 30)]
print(list(map(lambda x: x*2, a)))      # [2, 4, 6]
print(list(filter(lambda x: x%2==1, a)))# [1, 3]
```

---

## itertools — powerful iteration tools
```python
from itertools import count, cycle, repeat, chain, islice, takewhile

# an infinite counter (careful!) + limiting it with islice
print(list(islice(count(start=5, step=2), 5)))   # [5, 7, 9, 11, 13]

# repetition
print(list(islice(repeat("Hi"), 3)))             # ['Hi', 'Hi', 'Hi']

# cycling
print(list(islice(cycle("AB"), 5)))              # ['A','B','A','B','A']

# chaining
print(list(chain([1,2], [3,4])))                 # [1, 2, 3, 4]

# until a condition stops it
print(list(takewhile(lambda x: x<10, count(0,3)))) # [0,3,6,9]
```

---

## Memory: list vs iterator
- A **list** keeps all its elements in memory.
- An **iterator/generator** computes an element when it is "fetched".  
For large data or streams, generators are better.

```python
# a list comprehension
squares_list = [x*x for x in range(10_000)]  # uses more memory

# a generator expression
squares_gen = (x*x for x in range(10_000))   # minimal memory
```

---

## [1] Practical exercise #4

**Task:**  
Write a modular program that:
1) creates an **iterator** `EvenRange(start, stop)` — returns only the even numbers in the range [start, stop);  
2) uses a **generator** `chunked(iterable, size)` — returns the elements in groups (lists) of a given size;  
3) in the main block, uses `zip` + `enumerate` to show the groups with their indices;  
4) for the analysis, shows the memory difference between a `list` and a generator.

**Code:**
```python
class EvenRange:
    def __init__(self, start, stop):
        self.current = start if start % 2 == 0 else start + 1
        self.stop = stop
    def __iter__(self):
        return self
    def __next__(self):
        if self.current >= self.stop:
            raise StopIteration
        val = self.current
        self.current += 2
        return val

def chunked(iterable, size):
    buf = []
    for item in iterable:
        buf.append(item)
        if len(buf) == size:
            yield buf
            buf = []
    if buf:
        yield buf

def main():
    er = EvenRange(3, 15)      # 4,6,8,10,12,14
    groups = chunked(er, 3)    # [[4,6,8], [10,12,14]]

    for idx, grp in enumerate(groups, start=1):
        print(f"Group {idx}:", grp)

    # the idea of a memory comparison (schematically)
    squares_list = [x*x for x in range(100_000)]      # a large list
    squares_gen = (x*x for x in range(100_000))       # a generator
    print("List size (number of elements):", len(squares_list))
    # a generator has no size in advance – elements are "fetched" when needed
    # print(len(squares_gen))  # not possible directly

if __name__ == "__main__":
    main()
```

**Tips:**  
- When needed, you can "slice" infinite/large iterators with `itertools.islice`.  
- `zip_longest` (itertools) is handy for iterating in parallel over collections of unequal length.

---

## Discussion and analysis
- `EvenRange` shows a minimal implementation of the iterator protocol.  
- The `chunked` generator works on streaming input and **does not need to build the whole list in advance**.  
- Combinations of `enumerate`+`zip`/`chain` let us process structured streams efficiently.
- On large volumes of data, generators are far more memory-efficient, but if we need **repeated access** to the elements, a list may be better.

**Conclusion:** iterators and generators are the backbone of "lazy evaluation" in Python — they let you write fast, memory-efficient and clear code.
