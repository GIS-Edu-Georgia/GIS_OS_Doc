# Package management: apt and dpkg

!!! info "Environment"
    The output of the read-only commands (`dpkg -S`, `apt-mark showhold`) comes from a real run (a system based on Ubuntu 24.04). Commands that change the system (`apt install`, `apt upgrade`) need `sudo` and were not run in this environment: their output is marked as an **example**.

## 1. Learning goals

- explain what a **package** and a **repository** are, and the difference between `apt` and `dpkg`;
- update the package list and the system (`apt update`, `apt upgrade`);
- install, remove and search for a package;
- find out which package a file belongs to (`dpkg -S`);
- fix common errors (lock, `Unable to locate package`, broken dependencies).

## 2. Introduction

On Debian/Ubuntu we install software with **packages**: an archive that contains files, metadata and dependencies. Package management is everyday administration: installing nginx, Docker and databases, and applying security updates. We used it in our lab tasks too (e.g. [System Update](../../tasks/task5.md)).

## 3. Theory

### apt and dpkg

| Tool | Level | What it does |
|---|---|---|
| **`dpkg`** | low | installs/removes a single `.deb` file and keeps the local database. **It does not download dependencies itself** |
| **`apt`** | high | downloads from repositories, resolves dependencies and uses `dpkg` |

```mermaid
flowchart LR
    R["Repository<br>(server)"] -->|apt update: download the list| L["Local list"]
    L -->|apt install| D["download .deb"]
    D -->|dependencies| DP["dpkg: install"]
    DP --> DB["Database of<br>installed packages"]
```

**Why two steps (`update` and `upgrade`):** `apt update` refreshes only the **list** (which versions are available) and installs nothing. `apt upgrade` updates the already installed packages according to that list. Without `update`, `apt` sees an old list.

### usrmerge and `dpkg -S`

On modern Ubuntu, `/bin` is a symbolic link to `/usr/bin` (see [FHS](../../linux/filesystem-hierarchy.md)). `dpkg` compares file paths **exactly**: so `dpkg -S /usr/bin/ls` finds it, while `dpkg -S /bin/ls` **does not**, even though both point to the same file.

## 4. Technical examples

Read-only commands (real output):

```bash
dpkg -S /usr/bin/ls
dpkg -S /bin/ls
apt-mark showhold
```

```text
coreutils: /usr/bin/ls
dpkg-query: no path found matching pattern /bin/ls
```

`apt-mark showhold` is empty when no package is held.

Management (an **example**, requires `sudo`):

```bash
sudo apt update
sudo apt upgrade
sudo apt install htop
```

```text
Reading package lists... Done
Building dependency tree... Done
The following NEW packages will be installed:
  htop
Setting up htop ...
```

## 5. Commands and code

| Command | What it does | Why |
|---|---|---|
| `sudo apt update` | refresh the package list | to see new versions |
| `sudo apt upgrade` | update the installed packages | security fixes |
| `sudo apt install package` | install with dependencies | getting a program |
| `sudo apt remove` / `purge` | remove / remove together with configs | `purge` also cleans up `/etc` |
| `sudo apt autoremove` | dependencies no longer needed | freeing disk space |
| `apt search word`, `apt show package` | search and information | finding the right package |
| `dpkg -l`, `dpkg -L package` | list of installed packages / a package's files | what we have and where |
| `dpkg -S /path` | which package a file belongs to | provenance |
| `sudo apt-mark hold package` | lock the version | avoiding an unwanted update |
| `sudo apt --fix-broken install` | fix broken dependencies | after an interrupted install |

## 6. Practical exercises

Part A: reading (safe):

```bash
dpkg -S /usr/bin/ls
dpkg -S /bin/ls                 # why does it not find it?
dpkg -L coreutils | head -5     # the package's files
apt-mark showhold
apt show coreutils 2>/dev/null | head -3
```

Part B: installing (**on a lab VM**, `sudo`):

```bash
sudo apt update
sudo apt install tree
tree -L 1 /etc | head
sudo apt remove tree
```

## 7. Expected result

Part A: `dpkg -S /usr/bin/ls` returns `coreutils: /usr/bin/ls`, while `/bin/ls` returns `no path found matching pattern /bin/ls`. This **is not an error**: it is a consequence of usrmerge (§3). The `apt show` command prints `Package`, `Version` and other fields (the output differs by version). The output of Part B is an **example**.

## 8. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `Could not get lock /var/lib/dpkg/lock-frontend` | another `apt`/update process is running | wait, or check `sudo lsof /var/lib/dpkg/lock-frontend`; do not delete the lock blindly |
| `Unable to locate package X` | the list is old or the name is wrong | `sudo apt update`, check `apt search X` |
| `dpkg -S /bin/ls` finds nothing | usrmerge: the path is `/usr/bin/ls` | use `readlink -f /bin/ls` and then `dpkg -S` |
| `Packages not valid yet` / `Release file is not valid yet` | the system clock is behind | `sudo chronyc makestep` (see the [troubleshooting reference](../../troubleshooting.md)) |
| `unmet dependencies` / the install was interrupted | broken dependencies | `sudo apt --fix-broken install`, then `sudo dpkg --configure -a` |
| An update broke a service | the new version is incompatible | `sudo apt-mark hold package`, and roll the version back to fix it |

## 9. Knowledge check

??? question "1. What is the difference between `apt update` and `apt upgrade`?"
    `update` refreshes only the package **list**; `upgrade` updates the installed packages using that list.

??? question "2. How does `apt` differ from `dpkg`?"
    `dpkg` works with a single `.deb` file without downloading dependencies; `apt` fetches from the repository and resolves dependencies.

??? question "3. Why does `dpkg -S /bin/ls` find nothing while `/usr/bin/ls` is found?"
    `/bin` is a link to `/usr/bin` (usrmerge); in the `dpkg` database the path is `/usr/bin/ls`.

??? question "4. What does `apt-mark hold` do?"
    It blocks a specific package from being updated.

??? question "5. What should you do if `apt` complains about a lock?"
    Wait for the other `apt`/`dpkg` process to finish; do not delete the lock file blindly.

## 10. Summary

- `apt` is the high level (dependencies), `dpkg` the low level (a single `.deb`).
- `update` refreshes the list, `upgrade` the packages.
- `dpkg -S` finds the owning package; because of usrmerge, use `/usr/bin/...`.
- Common errors: the lock, an old list, broken dependencies, a clock that is behind.

**Previous:** [Processes](processes.md) · **Next:** [the Linux module main page](index.md).
