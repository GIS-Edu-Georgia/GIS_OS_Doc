# 🌍 The history and evolution of the "Hello, World!" program

"Hello, World!" is the best-known first program, used in almost every programming language as the starting example. Its main idea is to print text on the screen with a minimal piece of code.  

The tradition began in the 1970s and continues to this day.

---

## 🟡 1974 – B (Brian Kernighan)

The first known version appeared in Brian Kernighan's article *A Tutorial Introduction to the Language B*.

```b
main( ) {
    extrn a, b, c;
    putchar(a); putchar(b); putchar(c); putchar('!*n');
}
a 'hell';
b 'o, w';
c 'orld';
```

➡️ It printed the text: **hello, world**

---

## 🔵 1978 – C (Kernighan & Ritchie)

The best-known version, which appeared in the book *The C Programming Language* (K&R).

```c
#include <stdio.h>

int main(void) {
    printf("hello, world\n");
    return 0;
}
```

---

## 🟠 1980s – Pascal

A simple example in Pascal:

```pascal
program Hello;
begin
  writeln('Hello, World!');
end.
```

---

## 🔵 1983 – C++

Bjarne Stroustrup's C++ example:

```cpp
#include <iostream>
using namespace std;

int main() {
    cout << "Hello, World!" << endl;
    return 0;
}
```

---

## 🟢 1987 – Perl

In Larry Wall's Perl:

```perl
print "Hello, world!\n";
```

---

## 🟡 1991 – Python

Guido van Rossum's Python became the simplest and most popular example:

```python
print("Hello, World!")
```

---

## 🟣 1995 – Java

```java
class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

---

## 🔴 1995 – JavaScript

```javascript
console.log("Hello, World!");
```

---

## ⚪ 2000s – modern languages

**Ruby**  
```ruby
puts "Hello, World!"
```

**Go (2009)**  
```go
package main
import "fmt"

func main() {
    fmt.Println("Hello, World!")
}
```

**Rust (2010)**  
```rust
fn main() {
    println!("Hello, World!");
}
```

---

# 🗂️ Timeline (Mermaid diagram)

```mermaid
timeline
    title Hello, World! Evolution
    1974 : B (Kernighan)
    1978 : C (K&R)
    1980s : Pascal
    1983 : C++
    1987 : Perl
    1991 : Python
    1995 : Java / JavaScript
    2000s : Ruby / Go / Rust
```

---

# 📌 Why did this become a tradition?

- **Simplicity** – it is the simplest possible example of a program.
- **Testing** – it makes it easy to check whether a new language, compiler or environment works.
- **A cultural symbol** – it spread around the world through books and teaching materials.
- **Universality** – almost every language has its own "Hello, World!" version.

---

✍️ **Originator of the idea**: Brian Kernighan (1974, the B language)  
📘 **Global spread**: *The C Programming Language* – Brian Kernighan & Dennis Ritchie (1978)
