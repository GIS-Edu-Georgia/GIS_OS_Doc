# Linux: the first work week (practice)

> **Who it is for:** anyone using the Linux terminal for the first time who has to complete "the first work week on Linux" (lectures 1-5, 42 tasks).
> **How to use it:** read from top to bottom. Each task has a command, **why** we run it, and **how we checked** it. At the end there are defence questions and a self-check.

**Markers in this document**

| Marker | Meaning |
|---|---|
| 🔴 | you must know this by heart |
| 💡 | why we do this |
| ✅ | how we checked that it is right |
| ⚠️ | a typical mistake (it happened to us too) |

> **A note on the examples.** The command results in this guide **were obtained in our teaching lab** (e.g. 31 lines, 15 ERRORs). Your numbers may differ if you create different data. Replace `<user>`, `<vm-ip>` and `FIRSTNAME-LASTNAME` with your own values.

---

## The picture on one page

### 1.1 Two computers

```mermaid
flowchart LR
    C["Client<br>(your computer)<br>prompt: you@laptop"] -- "SSH session<br>(encrypted connection)" --> S["Server<br>(VM, Ubuntu Server)<br>prompt: user@vm"]
    S -- "the command output<br>returns to the client" --> C
```

- The **client** starts the connection and types the command. The **server** runs it and sends the answer back.
- 🔴 **The first rule:** before every command, look at the `prompt` (`you@laptop` or `user@vm`). Our most common mistake was running a command on the wrong computer.
- 💡 `~/.ssh/config` and **the private key are on the client**. **The public key is on the server** (`~/.ssh/authorized_keys`). `linux-week1` is on the server.

### 1.2 The plan for the week

| Day | Tasks | Topic |
|---|---|---|
| 1 | 01-06 | logging in with SSH, getting to know the environment, the file system, a diagram |
| 2 | 07-12 | directories, paths, files, hidden files, copies |
| 3 | 13-18 | 30 documents, searching, sorting, copying/moving, deleting |
| 4 | 19-24 | logs: viewing, filtering, counting, <code>&#124;</code>, `tail -f` |
| 5 | 25-30 | configuration (`sed`), permissions (`chmod`) |
| 6 | 31-36 | releases, a symbolic link, `tar`, restoring, `gzip` |
| 7 | 37-42 | `scp`, reading errors, checking, handover, archive, defence |

### 1.3 The structure of the working directory

```text
linux-week1/
├── hello.txt  notes.txt  system-info.txt  system-map.txt  HANDOVER.txt
├── environments/
│   ├── dev/      app/ config/ logs/
│   ├── staging/  app/ config/ logs/
│   └── prod/     app/ config/ logs/
├── documents/    dev/ staging/ prod/        (30 documents, named ID.txt)
├── incoming/     (temporary; the empty subdirectories were deleted)
├── releases/     v1/ v2/                    (VERSION.txt, site/index.html)
├── current  ->  releases/v2                 (a symbolic link)
├── backups/      week1-backup.tar.gz, initial-environments/, initial-incoming/, config-before/
├── restore/      test/, returned/
├── reports/      paths.txt, inventory.txt, document-map.txt, errors.log, prod-errors.log,
│                 log-summary.txt, services.txt, warn-error.log, checklist.txt
├── transfer/     (the archive comes back here from Mint)
└── playground/   (trial experiments)
```

## Pages

| Page | What is inside |
|---|---|
| [Command reference](commands.md) | 🔴 by heart: tables of commands, operators and permissions |
| [Day 1](day1.md) - [Day 7](day7.md) | 42 tasks with commands, the reason and the check |
| [Error catalogue](errors.md) | what actually happened and how we fixed it |
| [Defence](defense.md) | 12 topics with short answers and the handover checklist |
| [Self-check](self-check.md) | 24 questions and answers |
| [Quiz](../quiz.md) | a test on this material (Quiz Hub) |

---

**Next:** [Command reference](commands.md)
