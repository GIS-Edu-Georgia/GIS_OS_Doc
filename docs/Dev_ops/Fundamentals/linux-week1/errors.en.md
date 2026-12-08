# Error catalogue (what happened to us in the lab)

| Error | Cause | How we fixed it |
|---|---|---|
| `No such file or directory` on a correct path | we ran the command **on the wrong computer** (the server's file on the client) | checking the `prompt`; `hostname` |
| `Could not resolve hostname <alias>` | the alias is only in the client's `~/.ssh/config`; we ran the command on the server | `exit` and run the command on the client |
| The `Host` block was written 3-4 times | the `cat >> ... <<EOF` command appended once for every time we ran it | `cp config.bak config` and append once |
| An old entry was lost from `~/.ssh/config` | it was deleted during manual editing | restore from `config.bak`. **Always make a copy first** |
| `sudo nano` for a personal file | the file is ours, it does not need `sudo` | just `nano` |
| `syntax error near unexpected token '('` | `(07)` (my label) was typed after the command | do not write a comment into the command |
| `mk: command not found` | a non-existent command (`md` is Windows) | `mkdir` |
| `grep -c ERROR` = 6, the real number = 5 | the message of an INFO line contains `ERROR` | check the level field: `$2=="ERROR"` |
| `checklist`: world-writable = 3 | `find -perm -o+w` catches the links too | `find . -not -type l -perm -o+w` |
| `ls -l current` did not find it | the wrong directory | the full path or the right `cd` |
| `rmdir: Directory not empty` | `rmdir` deletes only empty directories | first a `cp -r` copy, then `rm -r` |

---

**Previous:** [Day 7](day7.md) · **Next:** [Defence](defense.md)
