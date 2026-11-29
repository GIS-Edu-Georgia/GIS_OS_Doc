# Linux Cheat Sheet: commands

A quick reference: **command → what it does → example**. This page is general; the commands of our tasks (what we did and why) are separate: [command reference](../commands.md).

📄 **[Download the PDF version](linux-cheatsheet.pdf)** (6 pages, for printing; in Georgian).

!!! note "About the examples"
    The examples show typical usage. The real output of the commands, taken from our VM, is given on the task pages.

## Map: which command serves which job

```mermaid
flowchart LR
    A([Problem / job]) --> B[Files<br>and text]
    A --> C[Permissions<br>and users]
    A --> D[Processes<br>and services]
    A --> E[Disk<br>and system]
    A --> F[Network]
    A --> G[Packages<br>and archives]
    B --> B1[ls cd cp mv grep find]
    C --> C1[chmod chown sudo id]
    D --> D1[ps top kill systemctl journalctl]
    E --> E1[df du lsblk free uname]
    F --> F1[ip ss ping curl ufw ssh]
    G --> G1[apt tar rsync sha256sum]
```

**Why this grouping:** in practice we look for a command not by its name but by the job ("what is filling the disk?"). So the page is grouped by job.

---

## 1. Navigation and files { #files }

| Command | What it does | Example |
|----------|-------------|----------|
| `pwd` | the current directory | `pwd` |
| `ls -la` | a list with details, hidden files included | `ls -la /etc` |
| `cd` | change directory | `cd ~`, `cd -` (the previous place), `cd ..` |
| `mkdir -p` | a directory (nested ones too) | `mkdir -p backups/2026` |
| `touch` | an empty file, or update its time | `touch a.txt` |
| `cp -r` | copy (`-r` for a directory) | `cp -r app app.bak` |
| `mv` | move or rename | `mv old.txt new.txt` |
| `rm` / `rm -r` | delete (**there is no undo**) | `rm -r tmpdir` |
| `ln -s` | a symbolic link | `ln -s /etc/nginx/sites-available/app /etc/nginx/sites-enabled/` |
| `tree -L 2` | a tree, 2 levels deep (`apt install tree`) | `tree -L 2 /etc` |
| `stat` | owner, permissions, size, times | `stat file` |
| `file` | the file type, judged by its contents | `file /bin/ls` |

**Why `-p` and `-r`:** `mkdir -p` does not fail if the directory already exists; `cp -r` is needed because a plain `cp` does not copy a directory.

## 2. Text, searching, pipes { #text }

| Command | What it does | Example |
|----------|-------------|----------|
| `cat` | show a file | `cat /etc/hostname` |
| `less` | read page by page (`q` to quit, `/` to search) | `less /var/log/syslog` |
| `head -n` / `tail -n` | the first/last N lines | `tail -n 50 app.log` |
| `tail -f` | the last lines in real time | `tail -f /var/log/nginx/error.log` |
| `grep` | search for text | `grep -rn "error" /var/log` |
| `grep -i / -v / -c` | ignore case / exclude / count | `grep -vc "^#" file` |
| `find` | search for files | `find /var/log -name "*.log" -mtime +30` |
| `wc -l` | count lines | `wc -l file` |
| `sort`, `uniq -c` | sort, count repeats | `sort file` |
| `cut -d: -f1` | extract a column | `cut -d: -f1 /etc/passwd` |
| `awk` | work with columns | `awk '{print $1}' access.log` |
| `sed -i` | replace text in a file | `sed -i 's/old/new/g' file` |

### Pipes and redirection

| Symbol | Meaning |
|---------|-------------|
| <code>cmd1 &#124; cmd2</code> | the first one's output is the second one's input |
| `>` | output to a file (**overwrites**) |
| `>>` | output to the end of a file (appends) |
| `2>` | the error stream (stderr) to a file |
| `2>&1` | stderr to the same place as stdout |
| `&&` / <code>&#124;&#124;</code> | the next one only on success / on failure |

```bash
# the 10 most frequent IPs in a log (typical)
awk '{print $1}' access.log | sort | uniq -c | sort -rn | head
```

**Why this example:** it shows the power of the pipe: five small commands together do an analysis.

## 3. Permissions and users { #perms }

| Command | What it does | Example |
|----------|-------------|----------|
| `chmod` | permissions | `chmod 755 script.sh`, `chmod +x script.sh` |
| `chown` | owner | `sudo chown -R www-data:www-data /var/www/site` |
| `umask` | the default permissions of new files | `umask` |
| `sudo` | a command with root privileges | `sudo systemctl restart nginx` |
| `id`, `groups`, `whoami` | who I am and which groups I am in | `id` |
| `useradd -m -s /bin/bash` | create a user | `sudo useradd -m -s /bin/bash dev` |
| `usermod -aG` | add to a group (`-a` is essential) | `sudo usermod -aG docker k` |
| `passwd` | change a password | `sudo passwd dev` |
| `userdel -r` | delete a user together with their home | `sudo userdel -r dev` |

### chmod digits

| Digit | Permission | Meaning |
|-------|--------|-------------|
| 4 | `r` | read |
| 2 | `w` | write |
| 1 | `x` | execute |

The sum: `7 = rwx`, `6 = rw-`, `5 = r-x`, `4 = r--`. `755 = rwxr-xr-x` (owner / group / others). Common: `644` an ordinary file, `600` a secret (SSH key, `.pgpass`), `700` a private directory.

!!! warning "usermod -aG"
    Without `-a`, `usermod -G` **removes the user from all other groups**.

## 4. Processes and services { #proc }

| Command | What it does | Example |
|----------|-------------|----------|
| `ps aux` | all processes | `ps aux --sort=-%mem` the heaviest at the top |
| `top` / `htop` | processes in real time | `top` (`q` to quit) |
| `kill PID` | send a signal to a process (`-15` politely, `-9` by force) | `kill 1234` |
| `pkill` | the same, by name | `pkill -f myscript` |
| `systemctl status` | a service's state | `systemctl status nginx` |
| `systemctl start/stop/restart/reload` | control | `sudo systemctl reload nginx` |
| `systemctl enable --now` | enable at boot and start right now | `sudo systemctl enable --now fail2ban` |
| `systemctl list-units --failed` | failed services | `systemctl list-units --failed` |
| `journalctl -u` | a service's log | `journalctl -u nginx -n 50 --no-pager` |
| `journalctl -f` | the log in real time | `journalctl -f` |
| `jobs`, `bg`, `fg` | background jobs | `sleep 100 &` |
| `nohup cmd &` | a command that survives closing the terminal | `nohup ./run.sh &` |

**`reload` or `restart`:** `reload` re-reads the config without dropping connections; `restart` stops the service and starts it again.

## 5. Disk and file system { #disk }

| Command | What it does | Example |
|----------|-------------|----------|
| `df -h` | free space on the file systems | `df -h /` |
| `du -sh` | the size of a directory | `du -sh /var/log` |
| `lsblk` | disks and partitions | `lsblk` |
| `findmnt` | mounted file systems | `findmnt /` |
| `mount` | all mounts | `mount` |
| `free -h` | RAM and swap | `free -h` |
| `lsof +D` | who is using the files | `lsof +D /var/log` |

**The difference between `df` and `du`:** `df` counts at the file system level, `du` adds up the files. A gap between them often means that a process still holds a deleted file open.

## 6. Network { #net }

| Command | What it does | Example |
|----------|-------------|----------|
| `ip a` | IP addresses | `ip a` |
| `ip r` | routes | `ip r` |
| `ss -tlnp` | listening TCP ports and their processes | `sudo ss -tlnp` |
| `ping -c 4` | reachability | `ping -c 4 8.8.8.8` |
| `curl -I` | headers only | `curl -I http://localhost` |
| `curl -s` | silent mode | `curl -s http://localhost/health` |
| `dig` / `nslookup` | DNS | `dig example.com +short` |
| `traceroute` | the path to an address | `traceroute example.com` |
| `ufw status verbose` | the firewall state | `sudo ufw status verbose` |
| `ufw allow` | open a port | `sudo ufw allow 22/tcp` |
| `ssh` | connect | `ssh -i ~/.ssh/key k@192.168.56.10` |
| `scp` | transfer a file | `scp file k@host:/tmp/` |
| `rsync -avz` | efficient synchronisation | `rsync -avz ./site/ k@host:/var/www/site/` |

!!! tip "curl 200 OK is not always enough"
    To prove that it is the right site, compare `<title>` or `Content-Length`. See [Task 16](../tasks/task16.md).

## 7. Packages (Debian/Ubuntu) { #pkg }

| Command | What it does |
|----------|-------------|
| `sudo apt update` | refresh the package list |
| `sudo apt upgrade` | upgrade the installed packages |
| `sudo apt install package` | install |
| `sudo apt remove` / `purge` | remove / remove together with the configs |
| `sudo apt autoremove` | dependencies no longer needed |
| `apt search`, `apt show` | search, information |
| `dpkg -l` | installed packages |
| `dpkg -L package` | a package's files |
| `snap list` | snap packages |

!!! warning "apt \"not valid yet\""
    If the VM's clock has fallen behind, `apt` refuses: the fix is `sudo chronyc makestep`. See the [troubleshooting reference](../troubleshooting.md).

## 8. Archives and backup { #archive }

| Command | What it does | Example |
|----------|-------------|----------|
| `tar -czf` | create an archive (gzip) | `tar -czf site.tar.gz /var/www/site` |
| `tar -tzf` | view an archive's contents | `tar -tzf site.tar.gz` |
| `tar -xzf -C` | extract into a directory | `tar -xzf site.tar.gz -C /tmp` |
| `gzip` / `gunzip` | compress a single file | `gzip app.log` |
| `zip` / `unzip` | zip | `unzip a.zip` |
| `sha256sum` | a checksum | `sha256sum -c file.sha256` |
| `gpg --symmetric` | encrypt with a passphrase | `gpg --symmetric --cipher-algo AES256 a.tar.gz` |

**Why a checksum and encryption:** the checksum proves that the archive is not damaged; encryption protects the secrets (keys, passwords) if the archive is moved around.

## 9. System information { #sysinfo }

| Command | What it does |
|----------|-------------|
| `uname -a` | kernel and architecture |
| `cat /etc/os-release` | distribution and version |
| `hostnamectl` | hostname and system |
| `uptime` | running time and load |
| `lscpu` | processor |
| `timedatectl` | time and synchronisation |
| `date` | the current time |
| `last`, `who`, `w` | who logged in / who is here now |
| `history` | command history |

## 10. Bash and cron { #bash }

```bash
name="Giorgi"             # a variable: no spaces around =
echo "$name"              # quotes: safe
today=$(date +%F)         # a command's result in a variable

if [ -f "$file" ]; then   # -f is a file, -d a directory, -e exists, -z is empty
  echo "exists"
else
  echo "does not exist"
fi

for f in *.log; do        # a loop
  gzip "$f"
done
```

| Special variable | Meaning |
|-------------------|-------------|
| `$0` | the script's name |
| `$1 $2` | arguments |
| `$#` | the number of arguments |
| `$@` | all arguments |
| `$?` | the previous command's exit code (`0` = success) |

**A safe start for a script:** `#!/usr/bin/env bash` and `set -euo pipefail`: the script stops on an error, on an undeclared variable and on a pipe error.

### cron

```text
┌ minute (0-59)
│ ┌ hour (0-23)
│ │ ┌ day (1-31)
│ │ │ ┌ month (1-12)
│ │ │ │ ┌ day of the week (0-6)
* * * * *  command
```

| Expression | Meaning |
|--------------|-------------|
| `*/5 * * * *` | every 5 minutes |
| `0 2 * * *` | every day at 02:00 |
| `0 2 * * 0` | on Sunday at 02:00 |
| `0 9 1 * *` | on the first day of the month at 09:00 |

Commands: `crontab -e` (edit), `crontab -l` (list), `crontab -r` (**delete everything**). Always use full paths and `>> /path/log 2>&1`, because cron has a minimal environment.

## 11. Editors and terminal keys { #keys }

### nano

| Key | Action |
|---------|-----------|
| `Ctrl+O`, `Enter` | save |
| `Ctrl+X` | exit |
| `Ctrl+W` | search |
| `Ctrl+K` / `Ctrl+U` | cut / paste a line |

### vim (the minimum)

| Key | Action |
|---------|-----------|
| `i` | insert mode |
| `Esc` | command mode |
| `:wq` | save and exit |
| `:q!` | exit without saving |
| `/text` | search |

### Terminal

| Key | Action |
|---------|-----------|
| `Tab` | autocomplete |
| `Ctrl+C` | interrupt the current command |
| `Ctrl+R` | search the history |
| `Ctrl+L` | clear the screen |
| `Ctrl+A` / `Ctrl+E` | start / end of the line |
| `!!` | repeat the previous command (`sudo !!` with sudo) |

---

## Situation → command { #situations }

| Situation | Command |
|----------|----------|
| What is filling the disk? | <code>sudo du -h --max-depth=1 / &#124; sort -h</code> |
| Who is listening on port 80? | <code>sudo ss -tlnp &#124; grep :80</code> |
| Which process is eating RAM? | `ps aux --sort=-%mem` plus `head` |
| The service does not start. Why? | `systemctl status X` and `journalctl -u X -n 50` |
| Where is the file? | `find / -name "file" 2>/dev/null` |
| Where in the configs is a text written? | `grep -rn "text" /etc` |
| Bad owner/permissions? | `ls -l`, `namei -l /path` |
| Does the site answer locally? | `curl -I http://localhost` |
| What changed in the last hour? | `find /etc -mmin -60` |
| Who logged in over SSH? | `last`, `journalctl -u ssh` |
| Is the backup complete? | `sha256sum -c` and `tar -tzf` |
| The clock is wrong | `timedatectl`, `sudo chronyc makestep` |

## Dangerous commands { #danger }

| Command | Why it is bad | Safe alternative |
|----------|-------------|----------------------|
| `rm -rf /path` | there is no undo; a space in the path or an empty variable deletes everything | first `ls` on the same path; `rm -ri`; `trash-cli` |
| `chmod -R 777` | gives everyone everything | a specific `chmod`/`chown` |
| `dd of=/dev/...` | overwrites a disk | first `lsblk`, double-check the target |
| `crontab -r` | all cron jobs are deleted | `crontab -l > backup.cron` first |
| `> file` | empties the file | `>>` or a backup first |
| `kill -9` | the process cannot clean up | `kill -15` first |
| `sudo` on an unknown script | a malicious command as root | read the script first |

!!! danger "The rule"
    Before a destructive command, first run a safe variant on the same path (`ls`, `echo`, `--dry-run`), then the real one.

## Test your knowledge

The [command quiz](../quiz.md) also covers the topics of this page.
