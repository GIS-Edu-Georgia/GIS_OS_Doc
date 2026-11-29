# Processes: viewing, managing and signals

!!! info "Environment"
    The outputs come from a real run (a system based on Ubuntu 24.04, user `student`). PIDs, times and load will differ for you; the parts of the output that are constant (e.g. PID 1 is `systemd`) are left as they are.

## 1. Learning goals

- explain what a **process**, a **PID** and a **PPID** are, and the parent–child relationship;
- view processes with `ps`, and in real time with `top`/`htop`;
- run things in the background (`&`, `jobs`, `fg`, `bg`);
- stop a process with the right **signal** (`SIGTERM` vs `SIGKILL`);
- understand a process's state (`STAT`).

## 2. Introduction

A running program is a **process**. On a server we often need answers to: what is running? What is eating CPU/memory? How do we stop a hung program without losing anything? This topic answers those questions and connects to service management (`systemctl`) and monitoring.

## 3. Theory

### PID and the tree

Every process has a unique **PID** and a parent **PPID**. Everything starts with PID **1** (on our system `systemd`), whose PPID is `0`. The processes form a tree.

```mermaid
flowchart TD
    S["PID 1: systemd<br>PPID 0"] --> SSH["sshd"]
    S --> N["nginx (master)"]
    S --> C["cron"]
    SSH --> SH["bash (your session)"]
    SH --> P1["sleep 300 &<br>background"]
    SH --> P2["ls<br>instantaneous"]
    N --> W["nginx (worker)"]
```

**Why it matters:** when you stop a parent, the children often stop too. We see the tree with `ps -ef --forest` or `pstree`.

### Signals

We send a process a **signal**, and it (or the kernel) reacts:

| Signal | Number | Meaning | Use |
|---|---|---|---|
| `SIGHUP` | 1 | the terminal closed / reload the config | some services re-read their config |
| `SIGINT` | 2 | interrupt (`Ctrl+C`) | interactive interruption |
| `SIGTERM` | 15 | **polite** termination | the default of `kill`: the process cleans up and exits |
| `SIGKILL` | 9 | **forced** kill | the process cannot catch it; no cleanup happens |

**Rule:** first `kill PID` (`SIGTERM`), and only if that has no effect, `kill -9 PID`. `SIGKILL` can leave unfinished files and locks behind.

### STAT states

| Code | Meaning |
|---|---|
| `R` | running |
| `S` | waiting (sleeping): the most common |
| `D` | uninterruptible wait (I/O) |
| `T` | stopped |
| `Z` | zombie: finished, but the parent has not collected its result |
| `s` (at the end) | session leader |

## 4. Technical examples

```bash
sleep 300 &
jobs
kill %1
ps -eo pid,ppid,stat,comm --sort=pid | head -4
kill -l | head -3
```

Real output (some lines shortened):

```text
[1]+  Running                 sleep 300 &
Terminated
    PID    PPID STAT COMMAND
      1       0 Ss   systemd
      2       0 S    kthreadd
      3       2 S    pool_workqueue_release
 1) SIGHUP	 2) SIGINT	 3) SIGQUIT	 4) SIGILL	 5) SIGTRAP
 6) SIGABRT	 7) SIGBUS	 8) SIGFPE	 9) SIGKILL	10) SIGUSR1
11) SIGSEGV	12) SIGUSR2	13) SIGPIPE	14) SIGALRM	15) SIGTERM
```

Here you can see: PID 1 → `systemd` (PPID 0), and `kthreadd` is the parent of the kernel threads (PID 2).

## 5. Commands and code

| Command | What it does | Why |
|---|---|---|
| `ps aux` | all processes, owner, CPU/MEM | the overall picture |
| `ps -eo pid,ppid,stat,comm --sort=pid` | selected columns | clean, readable output |
| `ps -ef --forest` / `pstree` | the process tree | the parent–child relationship |
| `top`, `htop` | real time | what is eating resources |
| `pgrep -a name` | PID by name | cleaner than searching with grep |
| `kill PID`, `kill -9 PID` | send a signal | stopping |
| `pkill name` | stop by name | several instances |
| `command &`, `jobs`, `fg`, `bg` | background jobs | freeing the terminal |
| `nohup command &` | survives closing the terminal | long jobs |
| `systemctl status service` | the state of a service | a process as a service |

!!! warning "`kill -9` is the last resort"
    It gives the process no chance to clean up. First `SIGTERM`, then wait a few seconds.

## 6. Practical exercises

```bash
# 1. a background process
sleep 300 &
jobs
ps -o pid,ppid,stat,comm -p $!

# 2. stopping and resuming
fg                  # to the foreground (then Ctrl+Z stops it)
bg                  # let it continue in the background

# 3. stopping it
kill %1
jobs

# 4. the tree
ps -eo pid,ppid,stat,comm --sort=pid | head -5
pstree -p $$ | head -3
```

## 7. Expected result

```text
[1]+  Running                 sleep 300 &
    PID    PPID STAT COMMAND
  12345   12000 S    sleep          # the PID differs
Terminated
```

After `kill %1`, `jobs` no longer shows the job, and the message `Terminated` means it received `SIGTERM` and finished. Your PIDs will be different.

## 8. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `kill` does not stop the process | the process ignores `SIGTERM` or is in state `D` | `kill -9 PID` (the last resort); `D` is often waiting for I/O |
| `kill: (PID) - Operation not permitted` | it is another user's process | `sudo kill PID` |
| `No such process` | the PID is wrong or the process has already finished | `pgrep -a name`, check the PID |
| `Z` (zombie) processes pile up | the parent does not read the result | a zombie does not need `kill`: restart the **parent** |
| The process stops when the terminal is closed | `SIGHUP` | `nohup`, `tmux` or a `systemd` service |
| In `ps aux`, `ps` itself shows a high %CPU | a measurement artefact (it has only just started) | ignore it; see our [monitoring task](../../tasks/task20.md) |

## 9. Knowledge check

??? question "1. What is PID 1 and what is its PPID?"
    Its PID is `1`; on our system it is `systemd`, and its PPID is `0`. Every other process is its descendant.

??? question "2. What is the difference between `SIGTERM` and `SIGKILL`?"
    `SIGTERM` (15) is polite: the process can catch it and clean up. `SIGKILL` (9) is forced and cannot be caught.

??? question "3. How do you run a command in the background and see the list?"
    `&` at the end of the command (`sleep 300 &`); the list: `jobs`.

??? question "4. What does `STAT` `Ss` mean?"
    `S` is sleeping (waiting), the lower-case `s` is a session leader.

??? question "5. How do you deal with a zombie process?"
    A zombie cannot be killed; the parent has to be restarted or finish so that it collects the result.

## 10. Summary

- A process has a PID and a PPID; PID 1 (`systemd`) is the root of the tree.
- `ps`, `top`, `htop` and `pstree` let you see; `kill`/`pkill` stop.
- First `SIGTERM`, `SIGKILL` as the last resort.
- In the background: `&`, `jobs`, `fg`, `bg`; for long jobs `nohup`/`tmux`/`systemd`.

**Previous:** [Users and groups](users-groups.md) · **Next:** [Package management](package-management.md).
