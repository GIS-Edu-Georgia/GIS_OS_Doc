# Academy: Linux

The Linux fundamentals module: six lessons in sequence. Every lesson follows the same format: goals, introduction, theory, examples, commands, exercises, expected result, troubleshooting, knowledge check, summary.

```mermaid
flowchart LR
    A["1. Fundamentals"] --> B["2. File<br>system"]
    B --> C["3. Permissions"]
    C --> D["4. Users<br>and groups"]
    D --> E["5. Processes"]
    E --> F["6. Package<br>management"]
```

| # | Lesson | What you will learn |
|---|---|---|
| 1 | [Linux fundamentals](fundamentals.md) | kernel, distribution, shell, first commands |
| 2 | [File system](filesystem.md) | managing files, links, searching |
| 3 | [Permissions](permissions.md) | `chmod`, `chown`, `umask` |
| 4 | [Users and groups](users-groups.md) | UID/GID, `/etc/passwd`, `sudo` |
| 5 | [Processes](processes.md) | `ps`, `kill`, signals |
| 6 | [Package management](package-management.md) | `apt`, `dpkg` |

**Related material:** [FHS: the filesystem hierarchy](../../linux/filesystem-hierarchy.md) · [Linux Cheat Sheet](../../linux/cheatsheet.md) · [Practice: the first week](../../linux-week1/index.md) · [Practice: administration](../../linux-practice2/index.md) · [Practice: networking](../../linux-network/index.md) · [Quizzes](../../quiz.md) · [Command reference](../../commands.md)
