# Linux fundamentals: the system, the shell and your first commands

!!! info "Environment"
    The lesson is based on **Ubuntu Server 24.04 LTS** and an ordinary user (`student` in the examples below). Outputs are marked as **examples**: your versions, dates and sizes will differ. The outputs of the file and folder exercises come from a real run (on a system based on Ubuntu 24.04); the outputs about system versions are not transcribed and will be different for you.

## 1. Learning goals

By the end of this lesson you will be able to:

- explain the difference between the **kernel**, a **distribution** and the **shell**;
- find your way around the terminal with `pwd`, `ls` and `cd`, and use absolute and relative paths;
- read the notation of a command (`command [options] [arguments]`);
- find help with `--help`, `man`, `type` and `which`;
- use `|` (pipe) and `>` (redirect), and understand what stdin, stdout and stderr mean.

## 2. Introduction

In DevOps most servers run Linux, and you interact with them mainly from the terminal (over SSH): often there is no graphical interface at all. That is why a solid knowledge of Linux is the foundation for every other topic (Docker, CI/CD, monitoring).

This lesson is the **starting point**: we learn what the system consists of and how to talk to it.

## 3. Theory

### Kernel, distribution, shell

| Concept | What it is | Example |
|---|---|---|
| **Kernel** | the core of the system: manages the hardware, memory, processes and files | the Linux kernel |
| **Distribution** | the kernel + a set of programs, a package manager and configuration | Ubuntu, Debian, Rocky Linux |
| **Shell** | the program that reads your commands and passes them to the system | `bash` |
| **Terminal** | the window in which the shell runs | GNOME Terminal, an SSH client |

```mermaid
flowchart TB
    U["👤 User"] --> T["Terminal (window)"]
    T --> S["Shell: bash"]
    S --> P["Programs: ls, cp, grep ..."]
    P --> K["Linux Kernel"]
    K --> H["Hardware: CPU, RAM, disk, network"]
```

**Why does this matter?** When you see `bash: foo: command not found`, it is a message from the **shell** (it could not find the program), not a problem with the kernel or the distribution. Telling the layers apart makes troubleshooting easier.

### The structure of a command

```text
ls   -l   -a   /etc
│    │    │    └── argument (what it acts on)
│    └────┴─────── options (how it acts)
└───────────────── command (what it does)
```

Short options can be combined: `ls -la` is the same as `ls -l -a`. Long options start with two dashes: `ls --all`.

### Paths

- An **absolute** path starts with `/` and always refers to the same place: `/etc/hostname`.
- A **relative** path is counted from the current directory: `docs/readme.txt`.
- `.` is the current directory, `..` is the parent, `~` is your home directory.

### stdin, stdout, stderr and the pipe

Every program has three "channels": **stdin** (input), **stdout** (normal output) and **stderr** (errors).

```mermaid
flowchart LR
    A["command 1\nls /etc"] -- "stdout" --> B["| (pipe)"] --> C["command 2\nwc -l"] -- "stdout" --> D["screen"]
    A -. "stderr" .-> E["screen (errors)"]
```

- `>` writes stdout to a file (creating it afresh), `>>` appends to the end;
- `2>` writes stderr to a separate file;
- `|` passes the stdout of the first command as the stdin of the second.

## 4. Technical examples

### 4.1. Where am I and what is here

```bash
pwd
ls
ls -l
ls -la
```

- `pwd` shows the current directory;
- `ls -l` shows details (permissions, owner, size, time);
- `-a` shows hidden files too (names starting with a dot).

### 4.2. Moving around

```bash
cd /etc          # an absolute path
cd ..            # one level up
cd ~             # the home directory
cd -             # the previous directory
```

### 4.3. Help

```bash
ls --help | head -n 5
man ls
type cd
type ls
command -v bash
```

`type` shows what kind of command it is (a shell built-in, a file or an alias), while `command -v` shows the path.

## 5. Commands and code

| Command | What it does | Why we need it |
|---|---|---|
| `pwd` | the current directory | orientation |
| `ls -la` | the full list including hidden files | viewing files and permissions |
| `cd path` | change directory | moving around |
| `mkdir -p a/b` | create a directory (nested too) | building a working structure |
| `touch file` | create an empty file | for testing |
| `echo "text"` | print text | checking variables and redirects |
| `cat file` | the contents of a file | reading a small file |
| `less file` | page-by-page viewing (`q` to quit) | for a large file |
| `man command` | the full manual | finding the exact options |
| `history` | the command history | repeating a previous command |
| `clear` or `Ctrl+L` | clear the screen | clarity |
| `uname -r` | the kernel version | identifying the system |
| `cat /etc/os-release` | distribution information | which OS we are working on |

!!! tip "Keyboard shortcuts"
    `Tab` completes a name, `↑` brings back the previous command, `Ctrl+C` stops the running command, `Ctrl+R` searches the history, `Ctrl+D` closes the session.

## 6. Practical exercises

**Exercise 1.** Find out about the system: `cat /etc/os-release`, `uname -r`, `whoami`, `hostname`.

**Exercise 2.** Create a working structure and move into it:

```bash
cd ~
mkdir -p projects/demo/{src,docs}
cd projects
pwd
ls -la demo
```

**Exercise 3.** Create files and list them recursively:

```bash
touch demo/src/app.sh demo/docs/readme.txt
ls -R demo
find demo | sort
```

**Exercise 4.** Pipe and redirect:

```bash
ls /etc | wc -l                 # how many entries are in /etc
ls /etc > /tmp/etc-list.txt     # the result into a file
ls /nonexistent 2> /tmp/errors.txt
cat /tmp/errors.txt
```

**Exercise 5.** History: run a few commands, then `history | tail -n 5`, and repeat the last command with `!!`.

## 7. Expected result

Exercises 2 and 3 (an example, from a real run; your dates and owner will differ):

```text
/home/student/projects
total 16
drwxrwxr-x 4 student student 4096 Nov 17 12:22 .
drwxrwxr-x 3 student student 4096 Nov 17 12:22 ..
drwxrwxr-x 2 student student 4096 Nov 17 12:22 docs
drwxrwxr-x 2 student student 4096 Nov 17 12:22 src
```

```text
demo
demo/docs
demo/docs/readme.txt
demo/src
demo/src/app.sh
```

Exercise 4: `cat /tmp/errors.txt` prints `ls: cannot access '/nonexistent': No such file or directory`: the error ended up in the file because we redirected **stderr** (`2>`).

## 8. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `command not found` | the command name is misspelled, or the program is not installed | check the spelling, `command -v name`, install the package if needed |
| `No such file or directory` | the path is wrong | `pwd`, `ls`; check upper/lower case (Linux is case-sensitive) |
| `Permission denied` | you do not have permission | see the lesson [Permissions](permissions.md) |
| The terminal has "frozen" | you may have pressed `Ctrl+S` | `Ctrl+Q` resumes the output |
| A command does not finish | the program is waiting for input or is working | `Ctrl+C` (stop) |

## 9. Knowledge check

??? question "1. How do the kernel and a distribution differ?"
    The kernel is the core of the system (managing the hardware, processes and memory). A distribution is the kernel + a complete set of programs, a package manager and configuration (e.g. Ubuntu).

??? question "2. How do an absolute and a relative path differ?"
    An absolute path starts with `/` and always refers to the same place; a relative path is counted from the current directory.

??? question "3. What does `ls -la /etc` do?"
    It shows the contents of `/etc` in detail (`-l`), including hidden files (`-a`).

??? question "4. What is the difference between `>` and `>>`?"
    `>` writes the file afresh (emptying the existing one), `>>` appends to the end.

??? question "5. How do you redirect only the errors to a file?"
    `command 2> errors.txt` (stderr is descriptor 2).

??? question "6. How do you find out what `cd` is — a program or a shell built-in?"
    `type cd`. It is a built-in, which is why it changes the directory in the shell itself.

## 10. Summary

- A Linux system consists of layers: hardware → kernel → shell/programs → user.
- A command = a name + options + arguments; for help, use `--help`, `man` and `type`.
- A path can be absolute or relative; `.`, `..` and `~` are important shortcuts.
- stdout and stderr are separate channels; `|`, `>`, `>>` and `2>` let us control them. This is the foundation of automation.

**Next lesson:** [File system](filesystem.md).
