# The file system: working with files, links and searching

!!! info "Connection to existing material"
    The **structure** of the directories (`/etc`, `/var`, `/usr` ...) is already described on the page [Filesystem Hierarchy Standard (FHS)](../../linux/filesystem-hierarchy.md). We do not repeat it here: we learn **how to manage** files and directories. The outputs come from a real run (an example, owner `student`).

## 1. Learning goals

- create, copy, move and delete files and directories (`mkdir`, `cp`, `mv`, `rm`);
- use wildcards (`*`, `?`, `{}`);
- tell a **hard link** from a **symbolic link**, and understand the **inode**;
- find files with `find` and text with `grep`;
- check disk space with `df` and `du`.

## 2. Introduction

In Linux "everything is a file": an ordinary document, a directory, a device, process information (`/proc`). That is why working with files safely and precisely is an everyday DevOps skill: copying configuration, searching logs, moving backups.

## 3. Theory

### Inode and name

A file's **contents** and **metadata** (size, owner, permissions, times) are stored in an **inode**. The **name** is simply an entry in a directory that points to the inode. So one inode can have several names.

```mermaid
flowchart LR
    subgraph DIR["Directory"]
        N1["file.txt"]
        N2["hard.txt"]
        N3["soft.txt"]
    end
    N1 --> I["inode 39846335\ncontents: hello"]
    N2 --> I
    N3 -. "path: file.txt" .-> N1
```

| Type | Created with | Points to | If we delete the original |
|---|---|---|---|
| **Hard link** | `ln original new` | the same inode | the data remains (the inode is deleted when the last name is deleted) |
| **Symbolic (soft) link** | `ln -s original new` | a path (a name) | the link becomes "broken" (dangling) |

A hard link cannot point to a directory or to another file system; a symbolic link can.

### Wildcards (globbing)

The shell itself expands the pattern, **before running the command**:

| Pattern | Means |
|---|---|
| `*` | any characters: `*.log` |
| `?` | exactly one character: `file?.txt` |
| `[abc]` | one character from the list |
| `{a,b}` | alternatives: `mkdir -p proj/{src,docs}` |

## 4. Technical examples

```bash
mkdir -p projects/demo/{src,docs}     # nested directories at once
cp file.txt backup.txt                # copy
cp -r demo demo-copy                  # copy a directory (-r recursively)
mv backup.txt archive/                # move (or rename)
rm file.txt                           # delete a file
rm -r demo-copy                       # delete a directory
```

!!! danger "rm has no recycle bin"
    You cannot undo an `rm`. Never run `rm -rf` with a pattern you have not fully checked. First see what it will match: `ls pattern`. Interactively: `rm -i`.

### Searching

```bash
find ~/projects -name "*.sh"                 # by name
find /var/log -type f -size +10M             # files larger than 10 MB
find . -type f -mtime -1                     # changed in the last 24 hours
grep -rn "ERROR" /var/log/myapp/             # text in files (recursively, with line numbers)
```

## 5. Commands and code

| Command | What it does | Why |
|---|---|---|
| `cp -a source destination` | copy, preserving permissions and times | for backups |
| `mv old new` | move/rename | changing the structure |
| `rm -i`, `rmdir` | delete with confirmation, delete an empty directory | safety |
| `ln`, `ln -s` | hard / symbolic link | one file in several places |
| `stat file` | inode, permissions, times | precise information |
| `file file` | determine the file type | does not rely on the extension |
| `find`, `grep -rn` | search for files / text | diagnosing logs and configs |
| `df -h` | free disk space on the file systems | "is the disk full?" |
| `du -sh directory` | the size of a directory | what is taking up space |
| `head`, `tail -n 20`, `tail -f` | the start / end of a file / follow it live | logs |

## 6. Practical exercises

**Exercise 1: links.**

```bash
cd ~/projects/demo
echo "hello" > file.txt
ln file.txt hard.txt
ln -s file.txt soft.txt
ls -li
stat -c '%n inode=%i links=%h' file.txt hard.txt soft.txt
rm file.txt
cat hard.txt
cat soft.txt
ls -l soft.txt
```

**Exercise 2:** create a `logs/` directory, put `a.log`, `b.log` and `c.txt` in it, and with a single command copy only the `.log` files to `backup/` (`cp logs/*.log backup/`).

**Exercise 3:** find all the `.sh` files in your home directory and count them with `find ... | wc -l`.

**Exercise 4:** find out which 5 directories take up the most space in `/var` (`sudo` is needed): `sudo du -h --max-depth=1 /var 2>/dev/null | sort -rh | head -n 5`.

## 7. Expected result

Exercise 1 (a real run; your inode numbers will be different):

```text
39846335 -rw-rw-r-- 2 student student    6 Nov 17 12:22 file.txt
39846335 -rw-rw-r-- 2 student student    6 Nov 17 12:22 hard.txt
39846336 lrwxrwxrwx 1 student student    8 Nov 17 12:22 soft.txt -> file.txt
file.txt inode=39846335 links=2
hard.txt inode=39846335 links=2
soft.txt inode=39846336 links=1
```

`file.txt` and `hard.txt` are **one inode** (`links=2`); `soft.txt` is a separate inode. After deleting `file.txt`:

```text
hello                                   # cat hard.txt: the data is alive
cat: soft.txt: No such file or directory  # the soft link is broken
lrwxrwxrwx 1 student student 8 ... soft.txt -> file.txt
```

## 8. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `cp: -r not specified; omitting directory` | a directory needs `-r` | `cp -r` or `cp -a` |
| `No space left on device` | the disk or the inodes have run out | `df -h` and `df -i`; find large directories with `du` |
| `ln: failed to create hard link ... Invalid cross-device link` | a hard link to another file system | use `ln -s` |
| The link shows in red / `No such file` | the symbolic link is broken | check the target with `ls -l` and restore the original |
| `find: Permission denied` | you lack permission on some directories | `2>/dev/null` to hide the noise, or `sudo` |
| A pattern does not work in quotes | `"*.log"` is not expanded by the shell | `find -name "*.log"` needs the quotes, `cp *.log` does not |

## 9. Knowledge check

??? question "1. What happens when you delete the original of a hard link?"
    The data remains, because another name still points to the inode. The inode is deleted only when the last name is deleted too.

??? question "2. Why does a symbolic link become broken?"
    It stores a **path**, not an inode. If the target file is deleted or moved, the path no longer points to anything.

??? question "3. How do `cp` and `cp -r` differ?"
    `-r` is needed for directories (recursive).

??? question "4. What will `find /var/log -type f -size +10M` find?"
    Every ordinary file in `/var/log` that is larger than 10 megabytes.

??? question "5. Why can `df -h` show free space while creating a file still fails?"
    The **inodes** may have run out: check `df -i`.

## 10. Summary

- A file name points to an inode; a hard link is the same inode, a symbolic link is a separate file that stores a path.
- `cp`, `mv` and `rm` are powerful, and `rm` is irreversible: check the pattern first.
- Use `find` and `grep -rn` for searching, and `df` and `du` for diagnosing space.

**Previous:** [Linux fundamentals](fundamentals.md) · **Next:** [Permissions](permissions.md).
