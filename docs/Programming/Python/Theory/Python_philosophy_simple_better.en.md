# Python's philosophy -- "Simple is better than complex."

## What does this principle mean?

This phrase is part of Python's philosophy, which is called the **Zen of
Python**.\
It expresses the main guideline for Python programmers.

-   **Simple:** code should be easy to read, understand and
    work with.\
-   **Better:** whenever possible, we should choose a simple solution
    over a complex one.\
-   **Than complex:** complex solutions are harder to understand,
    errors can creep in, and future maintenance becomes
    harder.

## Examples

### Simple code

``` python
# a simple, clear way
numbers = [1, 2, 3, 4, 5]
squared = [n**2 for n in numbers]
print(squared)
```

### Complex code (to be avoided)

``` python
# overly complex and confusing
squared = list(map(lambda x: x**2, [1, 2, 3, 4, 5]))
print(squared)
```

Both pieces of code give the same result, but the first is simpler and
easier to read.

## Conclusion

-   Simple code = fewer errors, easier reading, better learning.\
-   Python's philosophy advises us to always look for **the simple and
    clear way** instead of the complex one.

------------------------------------------------------------------------

## The Zen of Python -- Python's philosophy

Python has a special philosophy, often called the "Zen of Python".\
It is a set of 19 rules that guide programmers when writing
code.

You can see it directly in the Python REPL:

``` python
import this
```

------------------------------------------------------------------------

## The principles explained

### 1. Beautiful is better than ugly.

➡ Code should be pleasant and easy to read, not unplanned and
chaotic.

### 2. Explicit is better than implicit.

➡ Code should be clear and obvious, not hidden or vague.

### 3. Simple is better than complex.

➡ It is better to choose a simple solution than an overly complex one.

### 4. Complex is better than complicated.

➡ If complexity is necessary, it should still be written clearly.

### 5. Flat is better than nested.

➡ Avoid excessively nested code (nested loops, nested ifs).

### 6. Sparse is better than dense.

➡ Whitespace and blank lines make code easier to read.

### 7. Readability counts.

➡ Code is written for people too, not only for computers.

### 8. Special cases aren't special enough to break the rules.

➡ A consistent style is always better than looking for exceptions.

### 9. Although practicality beats purity.

➡ In real life, the practical way is sometimes better than the ideal one.

### 10. Errors should never pass silently.

➡ We should always know when an error happens.

### 11. Unless explicitly silenced.

➡ We may hide an error only when there is a deliberate reason to do
so.

### 12. In the face of ambiguity, refuse the temptation to guess.

➡ Code should not rely on assumptions.

### 13. There should be one-- and preferably only one --obvious way to do it.

➡ Standardized code and a consistent style matter.

### 14. Although that way may not be obvious at first unless you're Dutch.

➡ A joking reference to the author (Guido van Rossum is Dutch).

### 15. Now is better than never.

➡ It is better to act now than to postpone forever.

### 16. Although never is often better than *right* now.

➡ Haste and thoughtlessness can cause problems.

### 17. If the implementation is hard to explain, it's a bad idea.

➡ Code that cannot be explained simply is badly designed.

### 18. If the implementation is easy to explain, it may be a good idea.

➡ Understandable code = good code.

### 19. Namespaces are one honking great idea -- let's do more of those!

➡ Namespaces help us avoid name conflicts.

------------------------------------------------------------------------

## Summary

-   **The Zen of Python** is Python's core philosophy.\
-   The goal: code should be simple, understandable, beautiful and readable.\
-   If we follow these rules, we become better Python programmers.
