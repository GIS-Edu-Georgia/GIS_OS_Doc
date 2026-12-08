# Command reference

Every important command we used in Tasks 1-17: **what it does** and **why we needed it**. The commands are grouped by topic. At the end there is a diagnostics table: from the symptom to the first command.

```mermaid
flowchart TD
    A["Network and SSH<br>ip, ssh, ssh-copy-id"] --> B["Security<br>ufw, chmod, sshd -t"]
    B --> C["Services<br>systemctl, nginx -t"]
    C --> V["Editor<br>vim: i, Esc, :wq"]
    V --> D["Data<br>psql, pg_dump, cron"]
    D --> E["Containers<br>docker compose"]
    E --> F["Diagnostics<br>ss, curl, journalctl"]
```

## 1. Network and connecting

| Command | What it does | Why |
|----------|-------------|-------|
| `ip -4 a show enp0s8` | shows only the IPv4 address of one interface | we check that the Host-Only interface got the static `192.168.56.10` |
| `ip a` | all interfaces and addresses | the first step for a network problem: which interface is up |
| `VBoxManage list hostonlyifs` | the list of Host-Only networks on the host | we found out that `vboxnet0` is `192.168.56.1/24` |
| `sudo netplan try` / `sudo netplan apply` | `try` applies the config temporarily and rolls it back unless you confirm; `apply` makes it permanent | `try` protects us from being locked out if the YAML is wrong |
| `ping 192.168.56.10` | checks reachability | whether the host can see the VM |
| `ssh k@192.168.56.10` | connect to the VM | everyday access |
| `ssh -v k@...` | a detailed log | shows which key it tries and why it asks for a password |
| `ssh-keygen -t ed25519 -C "k@hostpc"` | create a modern key pair | for a secure login without a password |
| `ssh-copy-id k@192.168.56.10` | writes the public key into the server's `authorized_keys` | without the mistakes of copying by hand |

## 2. Security and permissions

| Command | What it does | Why |
|----------|-------------|-------|
| `sudo sshd -t` | checks the SSH config syntax without a restart | a restart with a faulty config locks you out of the server |
| `sudo systemctl restart ssh` | restart SSH | so that the new rules (`PasswordAuthentication no`) take effect |
| `chmod 700 ~/.ssh` | gives access to the directory to the owner only | SSH refuses the key if the permissions are too open |
| `chmod 600 file` | only the owner reads/writes | `authorized_keys`, `~/.pgpass`, `selfsigned.key` |
| `sudo ufw allow 22` / `80` / `443` | a firewall rule | only the necessary ports should be open |
| `sudo ufw status numbered` | the rules with numbers | to delete a rule: `sudo ufw delete N` |
| `sudo ufw status verbose` | the default policy (`deny incoming`) | we check that everything we do not want is closed |

!!! warning "Docker and UFW"
    A port published by Docker bypasses UFW. The only correct way is binding to `127.0.0.1:8080:80` (Task 15/16).

## 3. Services and Nginx

| Command | What it does | Why |
|----------|-------------|-------|
| `systemctl status nginx` | the service's state and its latest logs | whether it is running and what error was logged |
| `sudo systemctl enable --now nginx` | start now and at boot | so that it keeps working after a server restart |
| `sudo nginx -t` | checks the config syntax | **always** before a reload: a mistake will not damage the working site |
| `sudo systemctl reload nginx` | re-read the config without dropping connections | unlike a restart, it does not cut off the users |
| `sudo nginx -T` | shows the **full effective** config from all files | it revealed that the `app.test` block was not actually enabled |
| `ln -s sites-available/X sites-enabled/` | enable a site | `sites-available` is the store, `sites-enabled` is what is active |
| <code>sudo ss -tlnp &#124; grep :443</code> | who is listening on the port | `nginx -t` tells us OK, but this checks that the port is really open |
| `curl -I http://localhost/` | HTTP headers only | a quick check: status, size, server |
| `curl -I -H "Host: app.test" http://localhost/` | a Host header set by hand | testing a virtual host without DNS/hosts |
| <code>curl -s URL &#124; grep -i "&lt;title&gt;"</code> | gets the page title | tells two sites apart when `200 OK` is the same for both |
| `curl -kI https://localhost/` | `-k` does not verify the certificate's trust | when working with a self-signed certificate |
| <code>curl -vk https://... 2&gt;&amp;1 &#124; grep ...</code> | TLS details (version, subject, expiry) | `2>&1` is needed because `-v` writes to stderr |

!!! tip "Our lesson"
    `curl -I` showed the status, but could not tell two different sites apart. `Content-Length` and `<title>` told us the truth. In a hard case, `nginx -T` shows the file that is in effect, not the one we think we are writing.

## 4. Managing files (quick changes)

| Command | What it does | Why |
|----------|-------------|-------|
| <code>sed -i 's&#124;"8080:80"&#124;"127.0.0.1:8080:80"&#124;' file</code> | replaces text in a file | one command, without searching in nano; <code>&#124;</code> is the separator so that we do not need `/` |
| `sudo sed -i '44,$d' file` | deletes from line 44 to the end | to remove leftovers that got into the file by accident |
| `cat -n file` | with line numbers | you find the error line (`mgawm:44`) directly |
| `grep -n 'text' file` | search with the line number | we check that the change was written |
| `sudo tee file > /dev/null <<'EOF' ... EOF` | writes text into a root-owned file | `sudo` does not apply to `>`, while `tee` writes as root; `'EOF'` in quotes does not expand `$` variables |

!!! warning "A common mistake"
    `sudo tee ... <<EOF` must be run in the terminal, **not** in nano. In nano you write only the file's contents; otherwise the command itself ends up in the file as text (`unknown directive "sudo"`).

### Tailscale (a private network between devices)

| Command | What it does | Why |
|----------|-------------|-------|
| <code>curl -fsSL https://tailscale.com/install.sh &#124; sh</code> | installs Tailscale | the VM becomes a member of the tailnet |
| `sudo tailscale up` | connects to the account (authorisation by link) | the phone sees the VM directly |
| `sudo tailscale up --ssh` | Tailscale SSH: login with the tailnet identity, without keys (not chosen: it bypasses the `keys-only` rules) | an alternative to key-based login |
| `tailscale ip -4` | the device's `100.x.y.z` address | we put this IP in Nginx's `server_name` |

!!! info "Access from the phone"
    The full instructions with Electerm sync and the problems: [Access from the phone](setup/phone-access.md).

## 4a. Vim: the text editor on the server

**What it is:** Vim (Vi IMproved) is a terminal text editor. Its predecessor `vi` is on almost every Linux/Unix server, even when `nano` is not installed (a minimal container, recovery mode, an old server).

**Why we learn it:** a config (`sshd_config`, Nginx, `crontab -e`) is often opened in Vim by default. If you do not know the modes, you cannot even get out of the file. 15–20 commands are enough.

**The main idea: modes.** In Vim a key does different things depending on the mode: in Normal mode `dd` deletes a line, while in Insert mode `dd` is simply typed as text.

```mermaid
flowchart LR
    N["Normal<br>(navigation, commands)"] -- "i, a, o" --> I["Insert<br>(typing text)"]
    I -- "Esc" --> N
    N -- ":" --> C["Command-line<br>(:w, :q, :%s)"]
    C -- "Enter / Esc" --> N
    N -- "v, V" --> V["Visual<br>(selection)"]
    V -- "Esc" --> N
```

!!! tip "When you get lost"
    Press `Esc` a few times: you always get back to Normal mode. Then `:q!` + Enter gets you out without saving the changes.

### Opening, saving, quitting

| Command | What it does | Why |
|----------|-------------|-------|
| `vim file` / `sudo vim /etc/...` | opens a file (a non-existent one is created on save) | editing a system config needs `sudo` |
| `vim +25 file` | opens directly at line 25 | you go straight to the error line (from the `nginx -t` message) |
| `:w` | save | the change is written to disk |
| `:q` | quit (if there is no change) | Vim does not let you out of an unsaved file: `E37: No write since last change` |
| `:wq` or `:x` or `ZZ` | save and quit | the most common way to finish |
| `:q!` | quit without saving | something got messed up and you want to start over |
| `:w !sudo tee %` | save as root if you opened the file without `sudo` | on `E45: 'readonly' option is set` or Permission denied, without reopening |

### Switching modes

| Command | What it does | Why |
|----------|-------------|-------|
| `i` / `a` | Insert before the cursor / after the cursor | adding text in place |
| `I` / `A` | Insert at the start / end of the line | e.g. adding a `;` at the end of a line in Nginx |
| `o` / `O` | a new line below / above, and Insert | adding a new directive |
| `Esc` | back to Normal mode | every command starts from Normal |
| `v` / `V` | Visual: select by characters / whole lines | copying, deleting or indenting (`>`) a block |

### Navigation (Normal mode)

| Command | What it does | Why |
|----------|-------------|-------|
| `h` `j` `k` `l` | left, down, up, right | the arrows work too, but your hand stays on the home row |
| `w` / `b` | next / previous word | moving quickly within a line |
| `0` / `$` | start / end of the line | no need to walk along a long line with the arrows |
| `gg` / `G` | start / end of the file | jumping to a log's last entries |
| `:25` or `25G` | go to line 25 | to the line number in an error message |
| `Ctrl+d` / `Ctrl+u` | half a screen down / up | moving through a long config |
| `:set number` | line numbers | the editor's equivalent of `cat -n` |

### Editing

| Command | What it does | Why |
|----------|-------------|-------|
| `x` | delete a character | fixing one extra letter |
| `dd` / `3dd` | delete (cut) a line / 3 lines | the deleted text stays in the buffer and can be pasted with `p` |
| `dw` / `d$` | delete a word / to the end of the line | operator + motion: `d` + `w` |
| `yy` / `5yy` | copy (yank) a line / 5 lines | duplicating a `server` block |
| `p` / `P` | paste below / above | `dd` + `p` moves a line, `yy` + `p` pastes a copy |
| `u` / `Ctrl+r` | undo / redo | after deleting by mistake |
| `.` | repeat the last change | the same change on many lines |
| `>>` / `<<` | indent / unindent a line | in YAML (netplan, compose) indentation is critical |

### Search and replace

| Command | What it does | Why |
|----------|-------------|-------|
| `/text` | search downwards | e.g. `/listen` in the Nginx config |
| `?text` | search upwards | when searching backwards from the end of the file (`G`) |
| `n` / `N` | next / previous match | to go through every `server_name` in turn |
| `:%s/old/new/g` | replace in the whole file | like `sed -i 's/.../.../g'`, but you see the result |
| `:%s/old/new/gc` | replace, confirming each one | so that another place is not changed by accident |
| `:noh` | clear the search highlighting | the highlighted matches no longer get in the way of reading |

!!! info "The default editor"
    `crontab -e`, `git commit` and `visudo` open the editor according to the `$EDITOR` variable. If you want nano instead of Vim: `export EDITOR=nano` (permanently: in `~/.bashrc`) or `sudo update-alternatives --config editor`.

!!! tip "Exercise"
    The `vimtutor` command opens a 30-minute interactive lesson right in the terminal. Our quiz: [DevOps quizzes → Vim](quiz.md).

## 5. PostgreSQL, backup and cron

| Command | What it does | Why |
|----------|-------------|-------|
| `sudo -u postgres psql` | log in to the DB as postgres | the initial setup, creating roles and the DB |
| `\du`, `\l`, `\dt` | roles, databases, tables | psql's internal commands: we check what we created |
| `psql -h localhost -U appuser app_db` | log in as the application user | we check password authentication |
| `~/.pgpass` (`chmod 600`) | stores the password in a file | the script does not ask for the password, and it does not show in the command line |
| `pg_dump -w` | a copy of the database; `-w` never asks for a password | cron has nobody to type a password, so we need `.pgpass` |
| `tar -czf` / `tar -tzf` | archive / view the contents | compressing the backup and checking it before a restore |
| `crontab -e` / `crontab -l` | edit / view the cron jobs | automatic backup |
| `0 3 * * * ...` | every day at 03:00 | minute hour day month day-of-week; the load is low at night |
| `>> log 2>&1` | stdout and stderr are appended to the log | otherwise a cron error is invisible |
| `timedatectl` | the time zone | cron works on the system time (`Asia/Tbilisi`) |
| `flock -n lock command` | blocks simultaneous runs | the auto-deploy script does not run twice |

## 6. Logs and monitoring

| Command | What it does | Why |
|----------|-------------|-------|
| `journalctl -u ssh` | the SSH service's logs | on the new Ubuntu the process is `sshd-session`, so `_COMM=sshd` returns nothing |
| `journalctl _COMM=sudo` | every use of `sudo` | audit: who ran what |
| `journalctl -u nginx -n 50 --no-pager` | the last 50 lines | the reason a service failed |
| `sudo tail -f /var/log/auth.log` | watching the log live | login attempts in real time |
| `last -n 10` | the latest logins | who logged in, and from where (based on `wtmpdb`) |
| `grep "Failed password" /var/log/auth.log` | failed attempts | a sign of brute force |

## 6a. Resource monitoring

| Command | What it does | Why |
|----------|-------------|-------|
| `uptime` | running time and load average (1/5/15 min) | a quick assessment: compared with the number of CPU cores (`nproc`) |
| `free -h` | memory in human-readable form | the `available` column shows what is really free |
| `df -h /` | disk usage | whether the disk is filling up |
| <code>ps aux --sort=-%cpu &#124; head</code> | processes by CPU | the top consumers (`ps` itself shows up too; its percentage is an artefact) |
| <code>ps aux --sort=-%mem &#124; head</code> | processes by RAM | who is eating the memory |
| `htop` | an interactive monitor (F6 sort, F5 tree, F4 filter) | a live view and stopping a process |
| `docker stats --no-stream` | the containers' CPU/RAM/network/disk | `htop` shows containers as a single process |
| `iostat -x 1 3` | detailed disk statistics, 3 samples | `%iowait` and `%util` check the disk load; the first block is an average |
| `sudo iotop -oPa -b -n 3 -d 1` | disk usage by process | who is writing/reading (only the active ones) |
| `yes > /dev/null &` / `kill %1` | load one core artificially, and stop it | testing a monitoring tool |
| `nproc` | the number of CPU cores | to read the load average correctly |

## 6b. Disk management

| Command | What it does | Why |
|----------|-------------|-------|
| `df -h` / `df -i /` | space / inodes | a disk can also fill up by the number of files |
| <code>sudo du -xh / --max-depth=1 &#124; sort -rh &#124; head</code> | the first-level directories by size | finds the biggest; `-x` does not touch other disks, `sort -rh` sorts sizes like `4.3G` |
| `sudo find / -xdev -type f -size +50M` | files bigger than 50 MB | to find one particular big file |
| `find DIR -type f -mtime +30 -print` | **shows** files older than 30 days | before deleting we check what will be caught |
| `find DIR -type f -mtime +30 -delete` | deletes with the same filter | to delete the list already seen with `-print`; a name pattern (`-name`) limits the risk |
| `touch -d "45 days ago" file` | makes a file's date artificially old | a safe test of the delete command |
| `journalctl --disk-usage` / `sudo journalctl --vacuum-time=30d` | the journal's size / delete what is older than 30 days | cleaning up systemd's logs |
| `sudo apt clean` | deletes the cache of downloaded packages | ~200 MB in our case |
| `sudo apt autoremove --dry-run` | shows the unneeded packages | `--dry-run` deletes nothing |
| `docker system df` | Docker's space usage | `RECLAIMABLE` is often high because images share layers |
| `docker rmi name` | deletes a specific image | safer than `prune -a`: it does not touch the DB's volume |
| `sudo logrotate -d /etc/logrotate.d/FILE` | checks a log rotation config | `-d` is debug, it changes nothing |
| `sudo logrotate -v ...` | a real rotation run, with logging | after checking the config |

## 6c. Network diagnostics

| Command | What it does | Why |
|----------|-------------|-------|
| `sudo ss -tulnp` | every listening TCP/UDP port with its process | who listens on what; `0.0.0.0` is visible from outside, `127.0.0.1` only inside |
| `sudo ss -tlnp 'sport = :80'` | one particular port | which process holds it |
| `ss -tn state established` | established TCP connections | who is connected right now (SSH sessions, outgoing HTTPS) |
| `ss -s` | a summary of the sockets | a quick picture: how many connections there are |
| `nc -zv -w 2 HOST PORT...` | port reachability by scanning | `-z` without data, `-w 2` the timeout. **refused** = nobody is listening, **timeout** = a firewall drops it |
| `ip -br a` | the interfaces, briefly | which network has which IP (NAT, Host-Only, Tailscale, Docker) |
| `ip route` | the routing table | `default via ...` is the way out to the internet |
| `ping -c 3 1.1.1.1` | the internet without a name | whether routing and NAT work |
| `ping -c 3 ubuntu.com` | the internet by name | whether DNS works |
| `resolvectl status` | the DNS servers per interface | which DNS the system asks (`10.0.2.3` in VirtualBox NAT) |
| `sudo ufw status numbered` | the firewall rules with numbers | compare with the `ss` list: every open port is allowed in ufw |

## 6d. Security audit

| Command | What it does | Why |
|----------|-------------|-------|
| `awk -F: '$3 >= 1000 && $3 < 65534 {print $1}' /etc/passwd` | the real (non-system) users | UID 1000+ are people |
| <code>grep -vE '/(nologin&#124;false)$' /etc/passwd</code> | those who have a real shell | who can get into a terminal |
| `sudo passwd -S root` | the status of root's password | `L` = locked |
| `getent group sudo` | the members of the `sudo` group | who has root rights |
| <code>sudo grep -rvE '^\s*(#&#124;$)' /etc/sudoers /etc/sudoers.d/</code> | `sudoers` without the comments | to find a `NOPASSWD` line |
| `sudo -l` | what rights I have | checking your own rights |
| `sudo sshd -T` | the effective SSH config from all files | better than the file: it also accounts for overrides in `sshd_config.d/` |
| <code>sudo sshd -t &amp;&amp; sudo systemctl restart ssh</code> | check the config, then restart | restarting with a faulty config would lock you out |
| `sudo lastb -n 5` | failed logins | may be missing on the new Ubuntu; alternative: `grep -c "Failed password" /var/log/auth.log` |
| `sudo ufw status verbose` | the firewall status and the default policy | it should be `deny (incoming)` |
| `systemctl is-active fail2ban` | whether the service is running | a quick check |
| `sudo fail2ban-client status` / `status sshd` | the list of jails / a specific jail | `Total failed` checks that `fail2ban` really sees the failures |
| `sudo fail2ban-client set sshd unbanip IP` | unban an IP | if you banned yourself |
| `ssh -o PubkeyAuthentication=no -o BatchMode=yes fakeuser@HOST` | a deliberately failed attempt | testing `fail2ban` (fewer than 5, so that you are not banned) |
| `systemctl is-enabled unattended-upgrades` | automatic security updates | patches get installed in time |
| `grep -n restart docker-compose.yml` | which services have a `restart:` policy | before a reboot we check that the containers come up by themselves (`unless-stopped`) |
| <code>docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'</code> | the containers in a short table | `Up 3 minutes (healthy)` confirms that the service has just come up |
| <code>systemctl is-active nginx postgresql fail2ban docker</code> | the status of several services at once | after a reboot all of them should be `active` |
| `sudo reboot` | reboot the VM | to apply the updated libraries and the postponed restarts all at once |
| `sudo gpasswd -d USER sudo` | removes a user from the `sudo` group | the principle of least privilege; the user remains |
| `sudo fail2ban-client get sshd ignoreip` | `fail2ban`'s exception addresses | we check that our own networks are protected from bans |
| <code>sudo tee /etc/ssh/sshd_config.d/10-hardening.conf</code> | hardening SSH with a separate file | a package upgrade does not overwrite it; `sshd -t` first |
| `sudo apt update && sudo apt upgrade -y` | update the index and the packages | if `unattended-upgrades` holds the lock, it waits; `needrestart` tells us which services need a restart |

## 6e. Time and synchronisation

| Command | What it does | Why |
|----------|-------------|-------|
| `timedatectl` | local and UTC time, the zone, `System clock synchronized` | the first command if `apt` or TLS fails strangely |
| `chronyc tracking` | the offset from NTP (`System time ... seconds slow`) | shows exactly how far the VM is behind (38032 s ≈ 10.5 h in our case) |
| `sudo chronyc makestep` | corrects the clock **right now** | `chronyd` corrects a big offset slowly (over days); this does it at once |
| <code>echo "makestep 1 -1" &#124; sudo tee /etc/chrony/conf.d/makestep.conf</code> | a permanent rule: an offset of more than 1 second is always corrected immediately | VMs get paused; the default `makestep 1 3` applies only to the first 3 updates |
| `date` | the current time | a quick check |

!!! warning "You will need this often"
    After the laptop sleeps or the VM is paused, the clock falls behind and `apt update` reports `Release file ... is not valid yet`. Details: [troubleshooting reference](troubleshooting.md).

## 6f. Exploring the file system

Detailed explanation: [The Linux file system hierarchy](linux/filesystem-hierarchy.md).

| Command | What it does | Why |
|----------|-------------|-------|
| `ls -la /` | the contents of the root with permissions and symbolic links | the first character is the type (`d`, `l`, `-`); `bin -> usr/bin` reveals the usr-merge |
| `tree -L 2 /` | a tree, 2 levels deep | a quick look at the structure (`sudo apt install tree`) |
| `findmnt` | the tree of mounts | what is mounted where, with which file system |
| `findmnt -t proc,sysfs,devtmpfs` | only the virtual file systems | `-t` filters by type |
| `findmnt --verify` | checks `/etc/fstab` | a faulty `fstab` stops the boot |
| `stat /` | owner, permissions, size, times, inode | the file's full metadata |
| `stat -c '%F %n' file...` | the file type in words | `regular file`, `directory`, `symbolic link`, `socket`... |
| `file -L /bin/ls` | the type of the file's contents; follows the link | shows that the program is an ELF binary and which loader it uses |
| `readlink -f /bin` | the final target of a symbolic link | `/bin` -> `/usr/bin` |
| `namei -l /var/run` | every component of a path, with permissions | shows the links and where access breaks |
| `mount` | the mounted file systems | `findmnt` is more readable |
| `lsblk` | disks and partitions as a tree | the physical devices and where they are mounted |
| `find /run -maxdepth 2 -type s` | find sockets | `-type`: `f`, `d`, `l`, `s`, `b`, `c`, `p` |
| `man hier` / `man file-hierarchy` | the official description of the hierarchy | local, and accurate for this system |

## 7. Docker and Compose

| Command | What it does | Why |
|----------|-------------|-------|
| `docker compose up -d` | builds/starts every service in the background | one command for the whole stack; on a change it recreates only what changed |
| `docker compose ps` | containers, status and ports | `127.0.0.1:8080->80/tcp` confirms that the port is local only |
| `docker compose logs -f web` | a service's logs | why a container keeps failing |
| `docker compose down` | tear down; the data (volume) stays | a safe stop |
| `docker compose down -v` | tear down + delete the volume | **deletes the DB**: we used it to solve the password problem when we did not mind losing the data |
| `docker compose exec db psql -U appuser` | a command in a running container | getting into the DB without publishing a port |
| `docker compose -f file up -d` | a specific compose file | when you are not in `~/docker-app` (`no configuration file provided`) |
| `docker ps` / `docker images` | containers / images | the general state |
| `healthcheck` + `depends_on: service_healthy` | web waits for the DB to be ready | the DB being started does not mean it is ready |

!!! info "The Postgres password"
    `POSTGRES_PASSWORD` takes effect only when the volume is initialised for the first time. After changing it, either `ALTER USER` or `down -v` (the data is lost).

## 8. SSL / TLS

| Command | What it does | Why |
|----------|-------------|-------|
| `openssl req -x509 -nodes -days 365 -newkey rsa:2048 ...` | your own certificate and key in one command | a local HTTPS test, without a CA |
| `-addext "subjectAltName=IP:...,DNS:..."` | the IP and hostname in the certificate | browsers no longer rely on the `CN` alone |
| `openssl x509 -in selfsigned.crt -noout -dates -subject` | the certificate's expiry and subject | we check what we issued |
| `ssl_protocols TLSv1.2 TLSv1.3;` | disables the old protocols in Nginx | SSLv3 and TLS 1.0/1.1 are insecure |

## 9. Git and documentation

| Command | What it does | Why |
|----------|-------------|-------|
| `git fetch` | gets the changes without changing the files | in auto-deploy we first check whether there is anything new |
| `git reset --hard origin/main` | makes the local copy exactly match the repo | no manual changes should remain on the server (there will be no merge conflict) |
| `git -c user.name=... -c user.email=... commit` | the author for this command only | we do not change the global config |
| `mkdocs serve -a 127.0.0.1:8001` | a local preview | we check the diagrams before publishing |
| `mkdocs gh-deploy --force` | builds and uploads to `gh-pages` | the GitHub Actions workflow does this by itself on push |
| `git init` | creates a new repo in the current directory | the start of version control (`.git/`) |
| `git config --global user.name/user.email` | the commit author for all repos | without it: `Author identity unknown`. Use the GitHub noreply address as the email |
| `git config --global init.defaultBranch main` | a new repo's branch will be `main` | applies only to **later** `git init`s |
| `git branch -m main` | rename the branch | when it came out as `master` |
| `git add .` / `git status` | stage the files / the state | before committing we check what goes in (`.env` must not appear) |
| `git check-ignore -v .env` | shows which rule ignores a file | confirms that the secret file is really protected |
| `git ls-files` | the files Git tracks | the final check: no file with passwords |
| `git commit -m "..."` / `git log --oneline` | save a snapshot / the history | recording and checking a change |
| `git status -sb` | a short status with the branch | `## main` shows in one line |
| `git pull --ff-only origin main` | only a fast-forward update | on a conflict the deploy stops and does not damage the files |
| `git rev-parse HEAD` | the full hash of the current commit | to compare before/after a deploy |
| `git diff --name-only OLD NEW` | the list of files changed between two commits | to decide whether `web` needs a restart |
| `ssh-keygen -t ed25519 -f ~/.ssh/github_docker_app -N ""` | a separate key for one specific repo (deploy key) | safer than a token: if it leaks, only this repo is affected |
| `ssh -T git@github-docker-app` | checks SSH access to GitHub | `Hi ezdanapak/docker-app! You've successfully authenticated` |
| `git remote add origin ...` / `git push -u origin main` | link the remote and the first push | `-u` remembers the `main → origin/main` link |
| `docker compose up -d --build --remove-orphans` | only the changed services are recreated, removed services are cleaned up | a deploy without tearing down; the site does not go offline |
| `docker compose restart web` | restart one service | a change to a bind-mounted file is not picked up by `up -d` |
| `curl -s -o /dev/null -w '%{http_code}' URL` | prints only the HTTP code | a health check in a script |
| `exec 9>lock; flock -n 9` | blocks simultaneous runs of a script | two deploys do not collide |
| `set -euo pipefail` | the bash script stops on an error | after a bad `pull` the rebuild does not run |

## Common diagnostics: symptom → first command

| Symptom | First command |
|----------|------------------|
| The site does not open | `curl -I localhost` in the VM, then <code>sudo ss -tlnp &#124; grep :80</code> |
| 443 does not work | <code>sudo ss -tlnp &#124; grep :443</code>, then <code>sudo nginx -T &#124; grep listen</code> |
| `nginx -t` failed | the error line, then `cat -n` on that file |
| The wrong site shows | <code>curl -s ... &#124; grep -i "&lt;title&gt;"</code> and <code>sudo nginx -T &#124; grep server_name</code> |
| SSH asks for a password | `ssh -v`, then `ls -ld ~/.ssh` and `ls -l ~/.ssh/authorized_keys` |
| A container keeps failing | `docker compose ps`, then `docker compose logs service` |
| cron does not work | `crontab -l`, then cron's log (`>> ... 2>&1`) |
| A port is visible from outside but should not be | `sudo ss -tlnp` (address `0.0.0.0` or `127.0.0.1`) |
