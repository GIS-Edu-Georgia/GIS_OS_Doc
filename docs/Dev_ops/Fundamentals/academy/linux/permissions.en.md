# Permissions: owner, group, chmod and umask

!!! info "Environment"
    The outputs come from a real run (a system based on Ubuntu, owner `student`). Dates are replaced with `DATE`.

## 1. Learning goals

- read the permission string of `ls -l` (`-rwxr-xr--`);
- change permissions with `chmod`, symbolically (`u+x`) and numerically (`640`);
- use `chown`/`chgrp` and understand `umask`;
- understand what `r`, `w` and `x` mean **on a directory**.

## 2. Introduction

Linux is a multi-user system: access to a file is determined by permissions. Many real incidents (an exposed secret file, or a service that cannot read a file) come from permissions set incorrectly.

## 3. Theory

```text
-rwxr-x---  1  student  developers  25  DATE  run.sh
│└┬┘└┬┘└┬┘     └──┬──┘  └────┬────┘
│ │  │  │         │          └── group
│ │  │  │         └── owner
│ │  │  └── others (other)
│ │  └── group (group)
│ └── owner (user)
└── type: - file, d directory, l symbolic link
```

| Permission | On a file | On a directory | Number |
|---|---|---|---|
| `r` | read | list the contents (`ls`) | 4 |
| `w` | write/modify | create/delete files in it | 2 |
| `x` | execute | enter it (`cd`) and access the files | 1 |

The numbers add up: `rwx` = 4+2+1 = **7**, `rw-` = **6**, `r--` = **4**. So `640` means: owner `rw-`, group `r--`, others `---`.

```mermaid
flowchart TD
    A["A process tries to access a file"] --> B{"Is it the owner?"}
    B -- "yes" --> U["the user permissions apply"]
    B -- "no" --> C{"Is it a group member?"}
    C -- "yes" --> G["the group permissions apply"]
    C -- "no" --> O["the other permissions apply"]
```

The system checks the first match (owner → group → others) and **does not continue**. `root` ignores most permission checks.

### umask

`umask` determines which permissions are **removed** from new files. A file starts with `666`, a directory with `777`. On Ubuntu an ordinary user has `umask 0002`: a new file gets `664`, a directory `775` (see below).

## 4. Technical examples

```bash
chmod u+x run.sh          # give the owner execute permission
chmod g+w,o-r file        # give the group write, take read away from others
chmod 640 secrets.env     # rw-r-----
chmod -R 750 ~/scripts    # recursively
sudo chown student:developers file
sudo chown -R www-data: /var/www/site    # owner, group = that user's group
```

## 5. Commands and code

| Command | What it does | Why |
|---|---|---|
| `ls -l`, `stat -c '%A %a %n' file` | permissions as text and as a number | we see them precisely |
| `chmod` | change permissions | access control |
| `chown`, `chgrp` | change the owner/group (`sudo`) | the right owner for a service |
| `umask` | the default permissions of new files | a safe default |
| `id` | your UID, GID and groups | which permissions we are working with |
| `namei -l /path/to/file` | permissions on every component of the path | "why can't I reach it?" |

!!! warning "Never `chmod 777`"
    `777` gives everyone everything. It hides the problem instead of solving it. First find out **who** needs what (`namei -l`, `id`) and give only that.

## 6. Practical exercises

```bash
cd ~/projects/demo
echo 'echo "hello from script"' > run.sh
ls -l run.sh
./run.sh                      # what happens?
chmod u+x run.sh
ls -l run.sh
./run.sh

touch file2
chmod 640 file2 && stat -c '%A %a %n' file2
chmod g+w,o-r file2 && stat -c '%A %a %n' file2
chmod 000 file2
cat file2                     # what happens?
chmod 600 file2               # restore

umask
touch umask_file; mkdir umask_dir
stat -c '%A %a %n' umask_file umask_dir
```

## 7. Expected result

A real run (some lines are shortened):

```text
-rw-rw-r-- 1 student student 25 DATE run.sh
bash: ./run.sh: Permission denied
-rwxrw-r-- 1 student student 25 DATE run.sh
hello from script
-rw-r----- 640 file2
-rw-rw---- 660 file2
cat: file2: Permission denied
0002
-rw-rw-r-- 664 umask_file
drwxrwxr-x 775 umask_dir
```

The first time, `./run.sh` could not run because it lacked `x`; after `chmod u+x` it ran. After `chmod 000` **even the owner** cannot read it (the permissions apply to the owner too).

## 8. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `Permission denied` on a script | it lacks `x` | `chmod u+x`; or run it as `bash run.sh` |
| `Permission denied` on a file, although the file has `r` | one of the directories on the path lacks `x` | `namei -l /full/path` |
| nginx cannot read the site's files | the owner/group or the `o` permission is wrong | `644` for files, `755` for directories, `chown :www-data` if needed |
| `chown: Operation not permitted` | only root can change the owner | `sudo chown ...` |
| `chmod -R 644 directory` locked the directories | a directory needs `x` | `chmod -R u+rwX,go+rX` (capital `X` applies only to directories and files that are already executable) |

## 9. Knowledge check

??? question "1. What does `rwxr-x---` mean?"
    Owner: `rwx` (7), group: `r-x` (5), others: `---` (0), i.e. `750`.

??? question "2. What do you need to delete a file in a directory?"
    The `w` and `x` permission on the **directory** (the file's own permission is not what decides it).

??? question "3. What permissions does a new file get with `umask 0022`?"
    `666 − 022 = 644` (`rw-r--r--`); a directory: `777 − 022 = 755`.

??? question "4. Why is `chmod 777` bad practice?"
    It frees every user from restrictions and hides the real cause; you should give only the permission that is needed.

??? question "5. How do you see which directory is blocking access?"
    `namei -l /full/path/to/file`.

## 10. Summary

- Permissions are defined for three groups: owner, group, others; each has `r`, `w`, `x`.
- `chmod` (permissions), `chown` (owner), `umask` (defaults).
- On a directory, `x` means "entering it"; access to a file depends on the whole path.
- Give the **minimum necessary** permission.

**Previous:** [File system](filesystem.md) · **Next:** [Users and groups](users-groups.md).
