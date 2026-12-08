# Python REPL (Read--Eval--Print Loop)

## What is the REPL?

**REPL** stands for **Read -- Eval -- Print Loop**. It is Python's
interactive console, where you can type code directly, get the result
and use it for quick testing.

-   **Read** -- reads the code you enter.\
-   **Eval** -- evaluates (executes) it.\
-   **Print** -- prints the result.\
-   **Loop** -- the process repeats until you stop it.

------------------------------------------------------------------------

------------------------------------------------------------------------

## Basic usage

### Simple calculations

``` python
>>> 2 + 2
4
>>> 10 / 3
3.3333333333333335
```

### Working with strings

``` python
>>> "Hello".upper()
'HELLO'
>>> "Python".replace("Py", "My")
'Mython'
```

### Importing and using modules

``` python
>>> import math
>>> math.sqrt(25)
5.0
>>> math.pi
3.141592653589793
```

### The last result is stored in the `_` variable

``` python
>>> 5 * 5
25
>>> _ + 10
35
```

------------------------------------------------------------------------

## Help in the REPL

-   **The `help()` function**

    ``` python
    >>> help(str)
    ```

    Prints detailed information about the string functions.

-   **The `dir()` function**

    ``` python
    >>> dir(list)
    ```

    Shows the list of methods for the given object.

------------------------------------------------------------------------

## Leaving the REPL

-   Type:

    ``` python
    >>> exit()
    ```

-   or press:

    -   **Windows** -- `Ctrl+Z` and then Enter\
    -   **Linux/Mac** -- `Ctrl+D`

------------------------------------------------------------------------

## How to use it effectively

1.  **Quick tests** -- you can check code fragments immediately.\
2.  **Learning code** -- `help()` and `dir()` give you useful
    information.\
3.  **Using the history** -- with the `↑` and `↓` keys you can bring back
    previous commands.\
4.  **An enhanced REPL** -- try **IPython**, which offers:
    -   Syntax highlighting\
    -   Autocomplete\
    -   Saved history

------------------------------------------------------------------------

## A short example

``` python
>>> name = "Giorgi"
>>> len(name)
6
>>> name[::-1]
'igroiG'
>>> for i in range(3):
...     print("Hello,", name)
...
Hello, Giorgi
Hello, Giorgi
Hello, Giorgi
```

------------------------------------------------------------------------

## Summary

-   **The Python REPL** is one of the most useful tools for quick
    testing and learning.\
-   It can be used on **Windows**, **Linux** and **macOS**.\
-   The main commands are: `help()`, `dir()`, `_`, `exit()`.\
-   For a better experience, try **IPython**.
