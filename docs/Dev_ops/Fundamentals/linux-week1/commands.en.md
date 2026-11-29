# By heart: the command reference

## 2.1 Navigation and files

| Command | What it does | Example |
|---|---|---|
| 🔴 `pwd` | where I am | `pwd` |
| 🔴 `cd <path>` | move into a directory (`..` up, `~` home, `-` previous) | `cd ~/linux-week1` |
| 🔴 `ls`, `ls -l`, `ls -a`, `ls -la` | list, details, hidden files too | `ls -la` |
| 🔴 `ls -R` | recursively (subdirectories too) | `ls -R ~/linux-week1` |
| 🔴 `mkdir`, `mkdir -p` | a directory; `-p` creates the parents too and does not complain about existing ones | `mkdir -p a/b/c` |
| 🔴 `touch f` | an empty file (or updates the time) | `touch a.txt` |
| 🔴 `cp f g`, `cp -r d1 d2` | copy (`-r` for a directory) | `cp -r env backup` |
| 🔴 `mv a b` | move or rename | `mv a.txt docs/` |
| 🔴 `rm f`, `rm -r d` | delete (**there is no recycle bin**) | `rm old.txt` |
| 🔴 `rmdir d` | delete only an **empty** directory | `rmdir empty` |
| 🔴 `cat f`, `head -N`, `tail -N`, `less f` | reading: whole, start, end, by pages | `tail -5 app.log` |
| 🔴 `tail -f f` | watch a file **live** (exit with `Ctrl+C`) | `tail -f live.log` |
| 🔴 `wc -l f` | the number of lines | `wc -l app.log` |

> 💡 In `less`: `/word` searches, `q` quits.

## 2.2 Searching

| Command | What it searches for | Example |
|---|---|---|
| 🔴 `find . -type f` | ordinary files (hidden ones too) | `find . -type f` |
| 🔴 `find . -type d` | directories | `find . -type d` |
| 🔴 `find . -name "*.txt"` | **by name** | `find . -name "*.log"` |
| 🔴 `find . -name ".*" -type f` | hidden files | |
| 🔴 `grep -r "text" path` | **in the contents**, recursively | `grep -r "DOC-017" documents` |
| 🔴 `grep -rl "text" path` | only the file names | |
| `grep -c "x" f` | the number of matching lines | |

> 💡 **Searching by name** (`find`) and **searching by contents** (`grep`) are different things: a name may say nothing about the contents.

## 2.3 Processing text

| Command | What it does |
|---|---|
| 🔴 `awk '$2=="ERROR"' f` | keeps the lines where the **second field** is ERROR (`$1` the first, `$2` the second ...) |
| 🔴 `awk '{print $4}' f` | prints only the fourth field |
| 🔴 `sort` | sorts |
| 🔴 `uniq` | collapses adjacent repeated lines into one (so `sort` first); `uniq -d` shows only the duplicates |
| 🔴 `sed -i 's/old/new/' f` | changes text in a file **in place** |
| `sed -n 1p f` | prints only the first line |
| `cut -d' ' -f2` | the second part, split on spaces |

## 2.4 Operators (the ones we need all the time)

| Operator | Meaning | Note |
|---|---|---|
| 🔴 `>` | output to a file, **overwrites** | the old contents are lost |
| 🔴 `>>` | output to a file, **appends to the end** | run it twice and it is added twice |
| 🔴 <code>&#124;</code> (pipe) | one command's output as the next one's input | <code>awk ... &#124; sort &#124; uniq</code> |
| 🔴 `*` | any characters in a name | `*.txt` |
| 🔴 `{a,b,c}` | a list | `mkdir -p env/{dev,prod}/app` |
| `$(...)` | a command's result as text | `echo "$(whoami)"` |
| `&&` | the second runs if the first succeeded | `cd x && ls` |
| `<<'EOF' ... EOF` | multi-line text | `cat > f <<'EOF'` |

## 2.5 Permissions

```text
-rwxr-xr--      <- the first column of ls -l
│└┬┘└┬┘└┬┘
│ │  │  └── others
│ │  └───── group
│ └──────── owner
└────────── type: - file, d directory, l link
```

| Letter | Digit | On a file | On a directory |
|---|---|---|---|
| 🔴 `r` | 4 | read | **list the names** |
| 🔴 `w` | 2 | write | create/delete files inside |
| 🔴 `x` | 1 | execute | **enter** and access what is inside |

| Number | In letters | Use |
|---|---|---|
| 🔴 `644` | `rw-r--r--` | a public file |
| 🔴 `640` | `rw-r-----` | visible to the group |
| 🔴 `600` | `rw-------` | a private file, a private key |
| 🔴 `700` | `rwx------` | a private directory |
| 🔴 `755` | `rwxr-xr-x` | an ordinary directory |
| ⛔ `777` | `rwxrwxrwx` | **do not use it**: it gives everyone everything |

The calculation: in each triple `r=4`, `w=2`, `x=1`, and we add them up. E.g. `rw-` = 4+2 = 6.

## 2.6 Links and archives

| Command | What it does |
|---|---|
| 🔴 `ln -s target link` | a symbolic link (a shortcut) |
| 🔴 `ln -sfn target link` | replaces an existing one (`-f` force, `-n` do not descend into the link) |
| `readlink link` | where it points |
| 🔴 `tar -czf a.tar.gz dir1 dir2` | create an archive + gzip |
| 🔴 `tar -tzf a.tar.gz` | the contents **without extracting** (`-tvzf` with details) |
| 🔴 `tar -xzf a.tar.gz -C dir` | extract into the given directory |
| `tar -xzf a.tar.gz path/file` | extract **just one** file |
| 🔴 `gzip -k f`, `gunzip f.gz` | compress (`-k` keeps the original), decompress |
| 🔴 `sha256sum f > f.sha`, `sha256sum -c f.sha` | a file's "fingerprint" and checking it (`OK`) |
| `cmp a b` | whether two files are exactly the same |

## 2.7 SSH and transfer

| Command | What it does |
|---|---|
| 🔴 `ssh user@host` or `ssh alias` | log in to the server |
| 🔴 `ssh-keygen -t ed25519 -f ~/.ssh/<name> -C "comment"` | a key pair |
| 🔴 `ssh-copy-id -i ~/.ssh/<name>.pub user@host` | the **public** key onto the server |
| 🔴 `ssh-keygen -lf <.pub file>` | the key's fingerprint |
| `ssh-keygen -lF <host>` | the fingerprint of the entry in `known_hosts` |
| 🔴 `scp source destination` | transfer a file over SSH (`alias:path` is the server side) |

## 2.8 System information

| Command | What it shows |
|---|---|
| 🔴 `whoami`, `hostname`, `pwd`, `echo ~` | the user, the computer's name, the location, home |
| 🔴 `cat /etc/os-release` | the distribution |
| 🔴 `uname -r` | the kernel version |
| 🔴 `df -h` | free disk space |
| 🔴 `du -sh <path>` | the size of a directory |
| 🔴 `ps aux`, `echo $$` | processes; the PID of the current shell |

---

**Previous:** [Main page](index.md) · **Next:** [Day 1](day1.md)
