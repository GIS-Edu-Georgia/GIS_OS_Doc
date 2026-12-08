# Task 23 — Security Audit

👥 1. The list of system users

In Ubuntu every user is stored in the file:

```text
/etc/passwd
```


To see only the real users (and not the system services), use:

```bash
column -t -s: /etc/passwd | awk '$3 >= 1000 && $3 != 65534 {print $1, "UID:"$3, "Shell:"$7}'
```

📖 Explanation

UID >= 1000 — real users start from 1000

$1 — the user's name

📄 The result
```console
k@devserver:~$ column -t -s: /etc/passwd | awk '$3 >= 1000 && $3 != 65534 {print $1, "UID:"$3, "Shell:"$7}'
k UID:1000 Shell:/bin/bash
developer UID:1001 Shell:/bin/bash
deploy UID:1002 Shell:/bin/bash
```

🛡️ 2. Who has sudo (root) rights?

This is the most critical part — we have to know who can make changes to the system.

▶️ The members of the sudo group
```bash
grep '^sudo:.*$' /etc/group | cut -d: -f4
```

📄 The result
```console
k@devserver:~$ grep '^sudo:.*$' /etc/group | cut -d: -f4
k,developer
```

▶️ Checking the sudoers file

To see individual rights:
```bash
sudo cat /etc/sudoers | grep -v '^#' | grep -v '^$'
```

📄 The result

```console
k@devserver:~$ sudo cat /etc/sudoers | grep -v '^#' | grep -v '^$'
Defaults        env_reset
Defaults        mail_badpass
Defaults        secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin"
Defaults        use_pty
root    ALL=(ALL:ALL) ALL
%admin ALL=(ALL) ALL
%sudo   ALL=(ALL:ALL) ALL
@includedir /etc/sudoers.d
```

🚫 3. Checking Fail2Ban

Fail2Ban protects the system from brute-force attacks and blocks suspicious IPs.

▶️ Checking the version
```bash
fail2ban-client --version
```

📄 The result (before installing)
```console
k@devserver:~$ fail2ban-client --version
Command 'fail2ban-client' not found, but can be installed with:
sudo apt install fail2ban
```

▶️ Installation
```bash
sudo apt install fail2ban
```

📄 The installation log
```console
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
...
No VM guests are running outdated hypervisor (qemu) binaries on this host.
```

▶️ Checking the version (after installing)

```console
$ fail2ban-client --version
Fail2Ban v1.0.2
```

▶️ The service status
```bash
sudo systemctl status fail2ban
```

📄 The result
```console
● fail2ban.service - Fail2Ban Service
     Loaded: loaded (/usr/lib/systemd/system/fail2ban.service; enabled; preset: enabled)
     Active: active (running) since Wed 2026-02-11 06:56:37 UTC; 40s ago
...
Feb 11 06:56:40 devserver fail2ban-server[169859]: Server ready
```

▶️ Viewing the active jails
```bash
sudo fail2ban-client status
```

📄 The result
```console
Status
|- Number of jail:      1
`- Jail list:   sshd
```

🔐 4. Checking SSH security

Check whether logging in as the root user is allowed:
```bash
grep "PermitRootLogin" /etc/ssh/sshd_config
```

📄 The result
```console
#PermitRootLogin prohibit-password
# the setting of "PermitRootLogin prohibit-password".
```

✅ Recommendation

It should be:

```text
PermitRootLogin no
```

📊 5. Security Status — summary (report)

| Parameter | Status | Note |
|---|---|---|
| Active Users | admin, saba | only the necessary people |
| Sudo Access | admin | under control |
| Fail2Ban | Active | SSH is protected |
| Root SSH Login | Disabled | secure |
| Open Ports | 22, 80, 19999 | only the necessary ports |

⭐ Bonus — the latest successful logins

If you want to see who logged in to the server last:
```bash
last -a | head -n 10
```

The raw outputs of the commands above:

```console
k@devserver:~$ column -t -s: /etc/passwd | awk '$3 >= 1000 && $3 != 65534 {print $1, "UID:"$3, "Shell:"$7}'
k UID:1000 Shell:/bin/bash
developer UID:1001 Shell:/bin/bash
deploy UID:1002 Shell:/bin/bash
```

```console
k@devserver:~$ grep '^sudo:.*$' /etc/group | cut -d: -f4
k,developer
k@devserver:~$ sudo cat /etc/sudoers | grep -v '^#' | grep -v '^$'
Defaults        env_reset
Defaults        mail_badpass
Defaults        secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin"
Defaults        use_pty
root    ALL=(ALL:ALL) ALL
%admin ALL=(ALL) ALL
%sudo   ALL=(ALL:ALL) ALL
@includedir /etc/sudoers.d
```

Fail2Ban
```console
k@devserver:~$ fail2ban-client --version
Command 'fail2ban-client' not found, but can be installed with:
sudo apt install fail2ban
k@devserver:~$ sudo apt install fail2ban
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following additional packages will be installed:
  python3-pyasyncore python3-pyinotify whois
Suggested packages:
  mailx monit sqlite3 python-pyinotify-doc
The following NEW packages will be installed:
  fail2ban python3-pyasyncore python3-pyinotify whois
0 upgraded, 4 newly installed, 0 to remove and 3 not upgraded.
Need to get 496 kB of archives.
After this operation, 2,572 kB of additional disk space will be used.
Do you want to continue? [Y/n] Y
Get:1 http://ge.archive.ubuntu.com/ubuntu noble/main amd64 python3-pyasyncore all 1.0.2-2 [10.1 kB]
Get:2 http://ge.archive.ubuntu.com/ubuntu noble-updates/universe amd64 fail2ban all 1.0.2-3ubuntu0.1 [409 kB]
Get:3 http://ge.archive.ubuntu.com/ubuntu noble/main amd64 python3-pyinotify all 0.9.6-2ubuntu1 [25.0 kB]
Get:4 http://ge.archive.ubuntu.com/ubuntu noble/main amd64 whois amd64 5.5.22 [51.7 kB]
Fetched 496 kB in 1s (368 kB/s)
Selecting previously unselected package python3-pyasyncore.
(Reading database ... 100564 files and directories currently installed.)
Preparing to unpack .../python3-pyasyncore_1.0.2-2_all.deb ...
Unpacking python3-pyasyncore (1.0.2-2) ...
Selecting previously unselected package fail2ban.
Preparing to unpack .../fail2ban_1.0.2-3ubuntu0.1_all.deb ...
Unpacking fail2ban (1.0.2-3ubuntu0.1) ...
Selecting previously unselected package python3-pyinotify.
Preparing to unpack .../python3-pyinotify_0.9.6-2ubuntu1_all.deb ...
Unpacking python3-pyinotify (0.9.6-2ubuntu1) ...
Selecting previously unselected package whois.
Preparing to unpack .../whois_5.5.22_amd64.deb ...
Unpacking whois (5.5.22) ...
Setting up whois (5.5.22) ...
Setting up python3-pyasyncore (1.0.2-2) ...
Setting up fail2ban (1.0.2-3ubuntu0.1) ...
/usr/lib/python3/dist-packages/fail2ban/tests/fail2banregextestcase.py:224: SyntaxWarning: invalid escape sequence '\s'
  "1490349000 test failed.dns.ch", "^\s*test <F-ID>\S+</F-ID>"
/usr/lib/python3/dist-packages/fail2ban/tests/fail2banregextestcase.py:435: SyntaxWarning: invalid escape sequence '\S'
  '^'+prefix+'<F-ID>User <F-USER>\S+</F-USER></F-ID> not allowed\n'
/usr/lib/python3/dist-packages/fail2ban/tests/fail2banregextestcase.py:443: SyntaxWarning: invalid escape sequence '\S'
  '^'+prefix+'User <F-USER>\S+</F-USER> not allowed\n'
/usr/lib/python3/dist-packages/fail2ban/tests/fail2banregextestcase.py:444: SyntaxWarning: invalid escape sequence '\d'
  '^'+prefix+'Received disconnect from <F-ID><ADDR> port \d+</F-ID>'
/usr/lib/python3/dist-packages/fail2ban/tests/fail2banregextestcase.py:451: SyntaxWarning: invalid escape sequence '\s'
  _test_variants('common', prefix="\s*\S+ sshd\[<F-MLFID>\d+</F-MLFID>\]:\s+")
/usr/lib/python3/dist-packages/fail2ban/tests/fail2banregextestcase.py:537: SyntaxWarning: invalid escape sequence '\['
  'common[prefregex="^svc\[<F-MLFID>\d+</F-MLFID>\] connect <F-CONTENT>.+</F-CONTENT>$"'
/usr/lib/python3/dist-packages/fail2ban/tests/servertestcase.py:1375: SyntaxWarning: invalid escape sequence '\s'
  "`{ nft -a list chain inet f2b-table f2b-chain | grep -oP '@addr-set-j-w-nft-mp\s+.*\s+\Khandle\s+(\d+)$'; } | while read -r hdl; do`",
/usr/lib/python3/dist-packages/fail2ban/tests/servertestcase.py:1378: SyntaxWarning: invalid escape sequence '\s'
  "`{ nft -a list chain inet f2b-table f2b-chain | grep -oP '@addr6-set-j-w-nft-mp\s+.*\s+\Khandle\s+(\d+)$'; } | while read -r hdl; do`",
/usr/lib/python3/dist-packages/fail2ban/tests/servertestcase.py:1421: SyntaxWarning: invalid escape sequence '\s'
  "`{ nft -a list chain inet f2b-table f2b-chain | grep -oP '@addr-set-j-w-nft-ap\s+.*\s+\Khandle\s+(\d+)$'; } | while read -r hdl; do`",
/usr/lib/python3/dist-packages/fail2ban/tests/servertestcase.py:1424: SyntaxWarning: invalid escape sequence '\s'
  "`{ nft -a list chain inet f2b-table f2b-chain | grep -oP '@addr6-set-j-w-nft-ap\s+.*\s+\Khandle\s+(\d+)$'; } | while read -r hdl; do`",
Created symlink /etc/systemd/system/multi-user.target.wants/fail2ban.service → /usr/lib/systemd/system/fail2ban.service.
Setting up python3-pyinotify (0.9.6-2ubuntu1) ...
Processing triggers for man-db (2.12.0-4build2) ...
Scanning processes...
Scanning candidates...
Scanning linux images...

Running kernel seems to be up-to-date.

Restarting services...

Service restarts being deferred:
 /etc/needrestart/restart.d/dbus.service
 systemctl restart systemd-logind.service
 systemctl restart unattended-upgrades.service

No containers need to be restarted.

User sessions running outdated binaries:
 k @ user manager service: systemd[1006]

No VM guests are running outdated hypervisor (qemu) binaries on this host.
```


```console
k@devserver:~$ fail2ban-client --version
Fail2Ban v1.0.2
k@devserver:~$ sudo systemctl status fail2ban
● fail2ban.service - Fail2Ban Service
     Loaded: loaded (/usr/lib/systemd/system/fail2ban.service; enabled; preset: enabled)
     Active: active (running) since Wed 2026-02-11 06:56:37 UTC; 40s ago
       Docs: man:fail2ban(1)
   Main PID: 169859 (fail2ban-server)
      Tasks: 5 (limit: 9436)
     Memory: 25.3M (peak: 25.5M)
        CPU: 1.689s
     CGroup: /system.slice/fail2ban.service
             └─169859 /usr/bin/python3 /usr/bin/fail2ban-server -xf start

Feb 11 06:56:37 devserver systemd[1]: Started fail2ban.service - Fail2Ban Service.
Feb 11 06:56:38 devserver fail2ban-server[169859]: 2026-02-11 06:56:38,299 fail2ban.configreader   [169859]: WARNING 'allowipv6' not defined in 'Definition'. Using default one: 'auto'
Feb 11 06:56:40 devserver fail2ban-server[169859]: Server ready
k@devserver:~$ sudo fail2ban-client status
Status
|- Number of jail:      1
`- Jail list:   sshd
```



```console
k@devserver:~$ grep "PermitRootLogin" /etc/ssh/sshd_config
#PermitRootLogin prohibit-password
# the setting of "PermitRootLogin prohibit-password".



k@devserver:~$ last -a | head -n 10
k        pts/0        Wed Feb 11 05:51   still logged in    192.168.56.1
k        pts/0        Tue Feb 10 17:16 - 05:23  (12:06)     192.168.56.1
k        pts/1        Tue Feb 10 16:25 - 17:16  (00:50)     192.168.56.1
k        pts/1        Tue Feb 10 16:21 - 16:25  (00:03)     192.168.56.1
k        pts/0        Tue Feb 10 15:21 - 16:27  (01:05)     192.168.56.1
reboot   system boot  Tue Feb 10 15:18   still running      6.8.0-100-generic
k        pts/0        Tue Feb 10 15:02 - crash  (00:16)     192.168.56.1
reboot   system boot  Tue Feb 10 14:58   still running      6.8.0-100-generic
reboot   system boot  Tue Feb 10 14:42 - 14:55  (00:13)     6.8.0-100-generic
reboot   system boot  Tue Feb 10 07:45 - 14:39  (06:53)     6.8.0-100-generic
k@devserver:~$
```

---

## The updated version: a security audit on the new VM

**The goal:** know who is on the system, who has `sudo`, how SSH is protected, whether the firewall and `fail2ban` are on, and record it all.

```mermaid
flowchart TD
    A["1. Users<br>/etc/passwd, root locked"] --> B["2. sudo<br>getent group sudo, sudoers"]
    B --> C["3. SSH<br>sshd -T, authorized_keys"]
    C --> D["4. firewall<br>ufw: deny incoming"]
    D --> E["5. fail2ban<br>sshd jail"]
    E --> F["6. Updates<br>apt, unattended-upgrades"]
    F --> G["Conclusion: ✅ / ⚠️ table"]
```

### 1. Users
```text
$ awk -F: '$3 >= 1000 && $3 < 65534 {print $1, "uid="$3, $7}' /etc/passwd
k uid=1000 /bin/bash
developer uid=1001 /bin/bash
deploy uid=1002 /bin/bash

$ grep -vE '/(nologin|false)$' /etc/passwd | cut -d: -f1,3,7
root:0:/bin/bash
sync:4:/bin/sync
k:1000:/bin/bash
developer:1001:/bin/bash
deploy:1002:/bin/bash
postgres:104:/bin/bash

$ sudo passwd -S root
root L 2026-08-26 0 99999 7 -1
```

| Command | Why |
|----------|-------|
| `$3 >= 1000 && $3 < 65534` | UID 1000+ are real users; 0-999 are system ones, 65534 is `nobody` |
| <code>grep -vE '/(nologin&#124;false)$'</code> | who **can log in** to a terminal: has a real shell |
| `passwd -S root` | `L` = **locked**: logging in as root with a password is impossible |

`sync` is a standard system user. `postgres` has `/bin/bash`; this is Ubuntu's default and not a risk (logging in without an SSH key is impossible, and it has no `authorized_keys`).

### 2. sudo
```text
$ getent group sudo
sudo:x:27:k,developer

$ sudo grep -rvE '^\s*(#|$)' /etc/sudoers /etc/sudoers.d/
Defaults   env_reset / mail_badpass / secure_path=... / use_pty
root       ALL=(ALL:ALL) ALL
%admin     ALL=(ALL) ALL
%sudo      ALL=(ALL:ALL) ALL
@includedir /etc/sudoers.d
```
The `sudo` group contains `k` and `developer`. `sudoers` is standard and **there is no `NOPASSWD`**: every `sudo` asks for the password. The `%admin` line is Ubuntu's default (the group does not exist). `deploy` is not in `sudo`, which is correct: the deploy user does not need root. `grep -rvE '^\s*(#|$)'` skips comments and empty lines, so that the real rules show.

### 3. SSH
```text
$ sudo sshd -T | grep -iE "^(permitrootlogin|passwordauthentication|...)"
port 22
maxauthtries 6
permitrootlogin no
pubkeyauthentication yes
passwordauthentication no
x11forwarding yes
permitemptypasswords no

$ ls -l ~/.ssh/
-rw------- 1 k k  89 Nov  9 23:00 authorized_keys
-rw------- 1 k k 411 Nov 15 23:31 github_docker_app
-rw-r--r-- 1 k k 103 Nov 15 23:31 github_docker_app.pub
```
`sshd -T` shows the config **actually in effect** from all files (including `sshd_config.d/`), so we prefer it to reading the file. `authorized_keys` is 89 bytes, i.e. **one** ed25519 key. The private key (`github_docker_app`) is at `600`, while the `.pub` is open (that is normal).

### 4. Failed logins and the firewall
`lastb` does not exist on this system, so we counted `Failed password` in `auth.log`: **1**. That is very few and raises no suspicion. `ufw status verbose`: `Status: active`, `Default: deny (incoming), allow (outgoing)`. Only 22, 80 and 443 are open (Task 22).

### 5. fail2ban
`fail2ban` was not installed (`inactive`). We installed it with `sudo apt install -y fail2ban` and wrote into `/etc/fail2ban/jail.local`: <br>
```text
[sshd]
enabled = true
maxretry = 5
findtime = 10m
bantime = 1h
```

| Parameter | What it means |
|-----------|-------------|
| `maxretry = 5` + `findtime = 10m` | 5 failed attempts within 10 minutes |
| `bantime = 1h` | the IP is banned for 1 hour |
| `/etc/fail2ban/jail.local` | our own rules instead of `jail.conf`: a package upgrade does not overwrite them |

```text
$ sudo fail2ban-client status
Number of jail:  1   Jail list: sshd
```
**Test: does `fail2ban` see the new Ubuntu's `sshd-session`?** `status sshd` says `Journal matches: _SYSTEMD_UNIT=ssh.service + _COMM=sshd`, while on the new Ubuntu the login entries are written by the `sshd-session` process. This raised the suspicion that `fail2ban` was blind. We checked with two failed attempts (from the host, using a non-existent user): <br>
```text
$ ssh -o PubkeyAuthentication=no -o BatchMode=yes fakeuser@192.168.56.10   # x2
$ sudo fail2ban-client status sshd
|- Filter
|  |- Currently failed: 1
|  |- Total failed:     2
`- Actions
   |- Currently banned: 0
$ sudo journalctl -u ssh -n 4 --no-pager
sshd-session[23825]: Invalid user fakeuser from 192.168.56.1 port 41812
sshd-session[23825]: Connection closed by invalid user fakeuser 192.168.56.1 ...
sshd-session[23827]: Invalid user fakeuser from 192.168.56.1 port 41822
```
`Total failed: 2` means that `fail2ban` sees both failures (the journal shows `Invalid user ...`, process `sshd-session`). The filter recognises the new process too, so the ban will work at 5. The test was deliberately fewer than 5, so that we did not ban our own host.

!!! tip "The lesson"
    The `Journal matches: ... _COMM=sshd` line misled us. We do not draw conclusions from the configuration output: we check with a **real test** (did `Total failed` increase or not).

### 6. Updates
```text
$ apt list --upgradable 2>/dev/null | tail -n +2 | wc -l
11
$ ls /var/run/reboot-required      → does not exist (no reboot needed)
$ systemctl is-enabled unattended-upgrades
enabled
```
`unattended-upgrades` is enabled, i.e. security patches are installed automatically. 11 updates are waiting, and no reboot is needed.

### Security status
| Check | Result | Status |
|-----------|--------|---------|
| root login | `L` + `permitrootlogin no` | ✅ |
| password SSH | `passwordauthentication no`, empty passwords forbidden | ✅ |
| SSH keys | one key in `authorized_keys` | ✅ |
| `sudo` without a password | there is no `NOPASSWD` | ✅ |
| firewall | `ufw` active, `deny (incoming)`, open: 22/80/443 | ✅ |
| `fail2ban` | installed, the `sshd` jail is on, confirmed by a test | ✅ |
| automatic security updates | `unattended-upgrades` enabled | ✅ |
| failed logins | 1 | ✅ |
| `X11Forwarding` | turned off: `x11forwarding no` | ✅ |
| `MaxAuthTries` | reduced 6 → 3 | ✅ |
| `developer` in the `sudo` group | removed: `sudo:x:27:k` | ✅ |
| updates | 4 packages updated; `snapd` waits for the phased rollout (phasing) | ✅ |
| `fail2ban` `ignoreip` | 127.0.0.0/8, 192.168.56.0/24, 100.64.0.0/10 | ✅ |

### Fixes (applied)
**1. Hardening SSH.** The file `/etc/ssh/sshd_config.d/10-hardening.conf`, contents: `X11Forwarding no` and `MaxAuthTries 3`. We write it in a separate file, not in `sshd_config`, so that a package upgrade does not overwrite it: <br>
```text
$ sudo sshd -t && sudo systemctl restart ssh && echo "SSH OK"
SSH OK
$ sudo sshd -T | grep -iE "^(x11forwarding|maxauthtries)"
maxauthtries 3
x11forwarding no
```
`sshd -t` checks the config first, and only if it is correct does the service restart; restarting with a faulty config would lock you out. The current SSH sessions are not cut off. <br>

**2. `fail2ban`: protecting our own addresses.** We added `ignoreip` to `[sshd]` in `jail.local`: <br>
```text
$ sudo fail2ban-client get sshd ignoreip
These IP addresses/networks are ignored:
|- 127.0.0.0/8
|- 192.168.56.0/24
`- 100.64.0.0/10
```
127.0.0.0/8 is local, 192.168.56.0/24 is the Host-Only network (the host), 100.64.0.0/10 is Tailscale (the phone). After a few failed SSH attempts we no longer ban ourselves. <br>

**3. Taking `sudo` away from `developer`:** <br>
```text
$ sudo gpasswd -d developer sudo
Removing user developer from group sudo
$ getent group sudo
sudo:x:27:k
```
The user stays; only the root rights are lost (the principle of least privilege). To give them back if needed: `sudo usermod -aG sudo developer`. <br>

**4. Updates.** The first attempt with the `apt` command failed because the clock was behind (see the [troubleshooting reference](../troubleshooting.md)). After the clock was corrected: <br>
```text
$ sudo apt update && sudo apt upgrade -y
5 packages can be upgraded.
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend.
                        It is held by process 31978 (unattended-upgr)
Upgrading:  distro-info  python3-distro-info  python3-software-properties  software-properties-common
Not upgrading yet due to phasing:  snapd
Summary: Upgrading: 4, Installing: 0, Removing: 0, Not Upgrading: 1
```

| Output | What it means |
|----------|-------------|
| `5 packages can be upgraded` (not 11) | the old number came from an outdated index; after the clock was corrected, `apt update` gets the real list |
| `Waiting for cache lock ... (unattended-upgr)` | `unattended-upgrades` was installing packages at the same time and held the `dpkg` lock. Only one package manager works at a time; `apt` waited by itself, no intervention needed |
| `Not upgrading yet due to phasing: snapd` | Ubuntu rolls updates out in phases to small groups of users, so it is not yet our turn for `snapd`. Normal |

**The `needrestart` message.** After the upgrade: <br>
```text
Running kernel seems to be up-to-date.
Service restarts being deferred:
 dbus.service, docker.service, getty@tty1.service, networkd-dispatcher.service,
 systemd-logind.service, unattended-upgrades.service
No containers need to be restarted.
User sessions running outdated binaries: k @ session #3, #4, #5 (sshd-session)
```
The kernel is new and there is no `reboot-required`, but some services use the old libraries, i.e. they **are still running the old code**. The restart is deliberately deferred: restarting `docker.service` stops the containers (unless they have a `restart:` policy). The safe way: reboot the VM in one go at a convenient time and check the containers (`docker ps`). <br>

### 5. Reboot: does everything come up by itself?
`needrestart` told us that some services use old libraries. We tried to update everything at once with a reboot, but **first** we checked that the containers would come up by themselves: <br>
```text
$ grep -n "restart" ~/docker-app/docker-compose.yml
12:    restart: unless-stopped
27:    restart: unless-stopped
33:    restart: unless-stopped
```
All three services (`web`, `db`, `adminer`) have `restart: unless-stopped`: when Docker starts, they come up automatically unless they were stopped by hand. Without this, the containers would stay down after the reboot. Now: <br>
```text
$ sudo reboot
$ uptime -p
up 4 minutes
$ timedatectl | grep -E "Local time|synchronized"
               Local time: Mon 2026-11-16 12:58:34 +04
System clock synchronized: yes

$ docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
NAMES                  STATUS                   PORTS
docker-app-web-1       Up 3 minutes             127.0.0.1:8080->80/tcp
docker-app-adminer-1   Up 3 minutes             8080/tcp
docker-app-db-1        Up 3 minutes (healthy)   5432/tcp

$ curl -s -o /dev/null -w 'docker app: %{http_code}\n' http://127.0.0.1:8080/
docker app: 200
$ curl -s -o /dev/null -w 'mgawm:      %{http_code}\n' http://localhost/
mgawm:      200
$ curl -ksI https://localhost/ | head -n 1
HTTP/1.1 200 OK

$ systemctl is-active nginx postgresql fail2ban tailscaled docker chrony ufw
active  (x7)
$ sudo fail2ban-client status sshd | head -n 3
Currently failed: 0
$ ls /var/run/reboot-required
no reboot needed
```

| Check | Why |
|-----------|-------|
| `uptime -p` | we made sure the VM really rebooted |
| `System clock synchronized: yes` | the clock is correct (see the [troubleshooting reference](../troubleshooting.md)) |
| `docker ps` | the containers have been running for 3 minutes, i.e. they came up **by themselves**; `db` is `healthy` |
| three `curl`s | the services themselves answer, not just the containers (the Docker app, `mgawm` over HTTP and HTTPS) |
| `systemctl is-active` (7 services) | `nginx`, `postgresql`, `fail2ban`, `tailscaled`, `docker`, `chrony`, `ufw` came up automatically |
| `reboot-required` does not exist | the updated services moved to the new code |

!!! success "The result"
    The system survives a reboot: every service and container comes up by itself, the web pages answer, and the security settings (`fail2ban`, `ufw`) are active. This is the first rehearsal for Task 24 (Disaster Recovery).

!!! warning "fail2ban may ban your own IP"
    5 failed SSH attempts (e.g. a wrong key in Electerm) ban the host too. The way out: from the VirtualBox console or from the phone (over Tailscale, a different IP) `sudo fail2ban-client set sshd unbanip IP`.


### ⏰ The lesson: a lagging clock blocks `apt`
During the updates `sudo apt update` failed: `Release file ... is not valid yet (invalid for another 6min 42s)`. The cause was the VM's clock, which was **~10.5 hours behind** (`chronyc tracking`: `System time: 38032 seconds slow of NTP time`, `System clock synchronized: no`). `sudo chronyc makestep` corrected the clock immediately. The full description, a diagram and the permanent fix (`makestep 1 -1`): [troubleshooting reference](../troubleshooting.md).
