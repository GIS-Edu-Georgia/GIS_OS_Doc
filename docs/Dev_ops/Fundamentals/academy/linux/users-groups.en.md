# Users and groups

!!! info "Environment"
    The outputs are of **two kinds**: the output of read-only commands comes from a real run (a system based on Ubuntu 24.04, user `student`). Commands that require `sudo` (`useradd`, `usermod`, `userdel`) could not be run in this working environment, so their output is marked as an **example**.

## 1. Learning goals

- explain what a **UID** and a **GID** are, and why `root` is special;
- read `/etc/passwd`, `/etc/group` and `/etc/shadow` and understand their fields;
- create, change and delete a user and a group (`useradd`, `usermod`, `userdel`, `groupadd`);
- use `sudo` correctly and understand the role of the `sudo` group;
- understand why `usermod -G` calls for care (`-aG`).

## 2. Introduction

In Linux every process and file has an owner. **Who** we are determines **what** we can do (see [Permissions](permissions.md)). On a server we often need separate users: for people, for services (`www-data`, `postgres`) and for automation (deploy). Poor management or excessive privileges are one of the main security risks.

## 3. Theory

### UID and GID

The system knows a user not by **name** but by **number** (the UID). The name is only for people.

| UID | Who it is |
|---|---|
| `0` | `root`: full privileges |
| `1`–`999` | system/service users (`daemon`, `www-data`...), which do not usually log in interactively |
| `1000`–`60000` | ordinary users (`UID_MIN`/`UID_MAX` from `/etc/login.defs`) |

Each user has a **primary group** (GID) and may have **supplementary groups**.

```mermaid
flowchart LR
    U["user student<br>UID 1000"] --> PG["primary group<br>student (GID 1000)"]
    U --> SG1["supplementary group<br>sudo"]
    U --> SG2["supplementary group<br>docker"]
    SG1 --> R1["right: sudo"]
    SG2 --> R2["right: docker socket"]
```

### Three files

| File | Contents | Permissions |
|---|---|---|
| `/etc/passwd` | accounts: name, UID, GID, home, shell | `644` `root:root` (everyone can read it) |
| `/etc/group` | groups and their members | `644` `root:root` |
| `/etc/shadow` | password **hashes** | `640` `root:shadow` (an ordinary user cannot read it) |

**Why the password hash is in a separate file:** `/etc/passwd` is readable by everyone (programs need it to translate a name into a UID). If the hashes were in it too, any user could copy them and try to crack them. That is why the hashes are in `shadow`, which only root and the `shadow` group can read.

An `/etc/passwd` entry (7 fields, separated by `:`):

```text
root:x:0:0:root:/root:/bin/bash
│    │ │ │ │    │     └── shell
│    │ │ │ │    └── home
│    │ │ │ └── comment (GECOS)
│    │ │ └── primary GID
│    │ └── UID
│    └── `x` = the password is in /etc/shadow
└── name
```

### sudo

`sudo` runs a command with root privileges. On Ubuntu this permission is held by the members of the `sudo` group. So making someone an administrator = adding the user to the `sudo` group.

## 4. Technical examples

Read-only commands (real output):

```bash
getent passwd root
ls -l /etc/passwd /etc/shadow /etc/group
getent group sudo
grep -E '^(UID_MIN|UID_MAX|UMASK)' /etc/login.defs
```

```text
root:x:0:0:root:/root:/bin/bash
-rw-r--r-- 1 root root   ... /etc/group
-rw-r--r-- 1 root root   ... /etc/passwd
-rw-r----- 1 root shadow ... /etc/shadow
sudo:x:27:<user>
UMASK		022
UID_MIN			 1000
UID_MAX			60000
```

(`<user>` is a substitution; for you, your own name will be in the `sudo` group.)

Management (an **example**, requires `sudo`):

```bash
sudo useradd -m -s /bin/bash lab1        # a new user with a home directory
sudo passwd lab1                         # set the password
sudo groupadd labteam                    # a new group
sudo usermod -aG labteam lab1            # add to the group
id lab1                                  # check
```

```text
uid=1001(lab1) gid=1001(lab1) groups=1001(lab1),1002(labteam)
```

## 5. Commands and code

| Command | What it does | Why |
|---|---|---|
| `id`, `id user` | UID, GID, groups | we see the effective permissions |
| `whoami`, `groups` | name / list of groups | a quick check |
| `getent passwd name` | the entry from every source (file, LDAP...) | more reliable than `grep /etc/passwd` |
| `useradd -m -s /bin/bash name` | create a user | `-m` creates the home directory, `-s` sets the shell |
| `passwd name` | change the password | the ability to log in |
| `usermod -aG group name` | **add** to a group | `-a` keeps the existing groups |
| `userdel -r name` | delete the user and their home | a clean removal |
| `groupadd`, `groupdel` | create/delete a group | organizing access |
| `last`, `who`, `w` | who logged in / who is here now | auditing |

!!! danger "`usermod -G` ≠ `usermod -aG`"
    Without `-a`, `-G` **replaces** the user's list of groups: they drop out of `sudo` and the other groups. Always use `-aG`.

## 6. Practical exercises

Part A: reading (safe anywhere):

```bash
id
getent passwd $(whoami)
cut -d: -f1,3,7 /etc/passwd | head -5
getent group sudo
```

Part B: a lab user (**only on a lab VM**, requires `sudo`):

```bash
sudo useradd -m -s /bin/bash lab1
sudo groupadd labteam
sudo usermod -aG labteam lab1
id lab1
# cleanup:
sudo userdel -r lab1
sudo groupdel labteam
```

!!! warning "Do not do this in production"
    The exercises create and delete accounts. On a real server `userdel -r` destroys the user's data. Always finish with the cleanup in the lab.

## 7. Expected result

Part A (the form of the real output; some values differ):

```text
uid=1000(student) gid=1000(student) groups=1000(student),27(sudo)
student:x:1000:1000:student:/home/student:/bin/bash
root:0:/bin/bash
daemon:1:/usr/sbin/nologin
bin:2:/usr/sbin/nologin
sudo:x:27:student
```

The `daemon` and `bin` lines are system users with the `nologin` shell: logging in to them directly is impossible. The output of Part B is an **example** (see §4).

## 8. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `useradd: Permission denied` | you do not have root privileges | `sudo useradd ...` |
| It still does not work after adding to a group | groups are loaded in a new session | log out and back in, or `newgrp group` |
| `sudo` disappeared after `usermod` | `-G` was used instead of `-aG` | `sudo usermod -aG sudo name` (as another admin) |
| `userdel: user is currently used by process` | a process of the user is running | close the session/process, then `userdel` |
| Login fails because of `nologin` | the shell is `/usr/sbin/nologin` | it is a system account; or `usermod -s /bin/bash` for a person |

## 9. Knowledge check

??? question "1. Why is the password hash not in `/etc/passwd`?"
    Because `/etc/passwd` is readable by everyone; the hashes are in `/etc/shadow` (`640 root:shadow`), so that an ordinary user cannot copy and crack them.

??? question "2. Which UIDs do ordinary users have on Ubuntu?"
    From `1000` to `60000` (`UID_MIN`/`UID_MAX` in `/etc/login.defs`); `0` is root.

??? question "3. How do you add `lab1` to the group `labteam` without losing the other groups?"
    `sudo usermod -aG labteam lab1`. `-a` keeps the existing ones.

??? question "4. What does the `x` field mean in `root:x:0:0:...`?"
    The password is stored in `/etc/shadow`.

??? question "5. How do you become an administrator on Ubuntu?"
    The user must be in the `sudo` group (`sudo usermod -aG sudo name`).

## 10. Summary

- Who you are = UID/GID + groups; `root` = UID 0.
- `/etc/passwd` (accounts), `/etc/group` (groups), `/etc/shadow` (hashes, restricted).
- `useradd -m`, `usermod -aG`, `userdel -r`: management; `-aG` always with the `-a`.
- `sudo` = root privileges for members of the `sudo` group; give the minimum.

**Previous:** [Permissions](permissions.md) · **Next:** [Processes](processes.md).
