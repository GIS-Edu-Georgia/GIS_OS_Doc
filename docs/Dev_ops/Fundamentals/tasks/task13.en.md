# Task 13 — Log Monitoring

```bash
k@devserver:~$ sudo grep -i "failed" /var/log/auth.log | tail -50
```

sudo 👉 means: run it with root rights

```console
/var/log/auth.log
```
Often only root can access the log file, so sudo is needed.

```console
grep -i "failed"
```
👉 grep = search in text <br>
👉 "failed" = what you are looking for <br>
👉 -i = case-insensitive (upper/lower case does not matter) <br>

So it will find:

- failed
- Failed
- FAILED
- FaIlEd

every entry like these.

```console
/var/log/auth.log
```

👉 this is the authentication log

It stores:

- SSH logins

- sudo usage

- failed login attempts

- root access

!!! danger
    A very important file for security 🔐

## Pipe

| (pipe)
```console
|
```

👉 this is called a pipe

It means:

the output of the left command is passed to the right one

That is:
```console
grep's result → tail takes it
```

## tail

tail -50
```console
tail -50
```

👉 shows the last 50 lines

So it does not show you everything (there may be thousands), only the last 50.


What does it do as a whole?

This command means:

🔍 find every line in auth.log that contains "failed" <br>
📋 take the last 50 of them <br>
👑 with sudo (root rights) <br>

So:

👉 it shows you the last 50 failed login / auth attempts.

## The result of running it
```console
2026-02-10T18:22:33.658001+00:00 
devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -i failed /var/log/auth.log
k@devserver:~$
```
This means:

👉 you yourself ran sudo grep <br>
👉 and that fact was written to auth.log <br>

So it found your own command in the log 😄 <br>

That is correct too — sudo is always logged. <br>


If it is empty (a new server, there have not been many attempts), an alternative:

```bash
sudo grep -iE "failed|invalid user|authentication failure" /var/log/auth.log | tail -50
```

```console
2026-02-10T18:22:33.658001+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -i failed /var/log/auth.log
2026-02-10T18:22:47.469729+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -iE 'failed|invalid user|authentication failure' /var/log/auth.log
k@devserver:~$
```





## sudo command
The last 20 sudo commands:
```{console hl_lines="1"}
sudo grep "sudo:" /var/log/auth.log | grep "COMMAND" | tail -20
2026-02-10T17:13:59.685114+00:00 devserver sudo:        k : TTY=pts/1 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl status nginx
2026-02-10T17:14:29.948587+00:00 devserver sudo:        k : TTY=pts/1 ; PWD=/home/k ; USER=root ; COMMAND=/usr/sbin/ufw status
2026-02-10T17:14:58.594500+00:00 devserver sudo:        k : TTY=pts/1 ; PWD=/home/k ; USER=root ; COMMAND=/usr/sbin/ufw allow 'Nginx HTTP'
2026-02-10T17:15:03.038327+00:00 devserver sudo:        k : TTY=pts/1 ; PWD=/home/k ; USER=root ; COMMAND=/usr/sbin/ufw status
2026-02-10T17:25:59.218241+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/nano /var/www/html/index.html
2026-02-10T17:27:23.318108+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/chown www-data:www-data /var/www/html/index.html
2026-02-10T17:27:27.489504+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/chmod 644 /var/www/html/index.html
2026-02-10T17:27:33.522669+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl restart nginx
2026-02-10T17:31:21.578612+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/apt update
2026-02-10T17:31:33.136576+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/apt install postgresql postgresql-contrib -y
2026-02-10T17:33:51.098655+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl status postgresql
2026-02-10T17:34:19.371906+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=postgres ; COMMAND=/usr/bin/psql
2026-02-10T17:38:06.226756+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl restart postgresql
2026-02-10T18:14:32.286438+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl status cron
2026-02-10T18:22:33.658001+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -i failed /var/log/auth.log
2026-02-10T18:22:47.469729+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -iE 'failed|invalid user|authentication failure' /var/log/auth.log
2026-02-10T18:24:10.143686+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl -u ssh --no-pager
2026-02-10T18:24:14.613397+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl -u ssh --no-pager
2026-02-10T18:24:20.196389+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -iE 'failed|invalid user|authentication failure' /var/log/auth.log
2026-02-10T18:24:30.113344+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep sudo: /var/log/auth.log
```



## SSH activity

```bash
k@devserver:~$ sudo journalctl -u ssh --since today --no-pager
```

```console
Feb 10 14:50:10 devserver systemd[1]: Starting ssh.service - OpenBSD Secure Shell server...
Feb 10 14:50:10 devserver sshd[1179]: Server listening on 0.0.0.0 port 22.
Feb 10 14:50:10 devserver sshd[1179]: Server listening on :: port 22.
Feb 10 14:50:10 devserver systemd[1]: Started ssh.service - OpenBSD Secure Shell server.
Feb 10 14:55:40 devserver sshd[1179]: Received signal 15; terminating.
Feb 10 14:55:40 devserver systemd[1]: Stopping ssh.service - OpenBSD Secure Shell server...
Feb 10 14:55:40 devserver systemd[1]: ssh.service: Deactivated successfully.
Feb 10 14:55:40 devserver systemd[1]: Stopped ssh.service - OpenBSD Secure Shell server.
-- Boot 2ba6d21ee0b24cc1b366189557eab650 --
Feb 10 15:01:39 devserver systemd[1]: Starting ssh.service - OpenBSD Secure Shell server...
Feb 10 15:01:39 devserver sshd[1142]: Server listening on 0.0.0.0 port 22.
Feb 10 15:01:39 devserver sshd[1142]: Server listening on :: port 22.
Feb 10 15:01:39 devserver systemd[1]: Started ssh.service - OpenBSD Secure Shell server.
Feb 10 15:01:46 devserver sshd[1144]: Accepted password for k from 192.168.56.1 port 64585 ssh2
Feb 10 15:01:46 devserver sshd[1144]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
Feb 10 15:01:47 devserver sshd[1146]: Accepted password for k from 192.168.56.1 port 64586 ssh2
Feb 10 15:01:47 devserver sshd[1146]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
-- Boot 8b1c45c31fbc4c0aacc96b6b757bda38 --
Feb 10 15:21:21 devserver systemd[1]: Starting ssh.service - OpenBSD Secure Shell server...
Feb 10 15:21:21 devserver sshd[999]: Server listening on 0.0.0.0 port 22.
Feb 10 15:21:21 devserver sshd[999]: Server listening on :: port 22.
Feb 10 15:21:21 devserver systemd[1]: Started ssh.service - OpenBSD Secure Shell server.
Feb 10 15:21:22 devserver sshd[1001]: Accepted password for k from 192.168.56.1 port 51849 ssh2
Feb 10 15:21:22 devserver sshd[1001]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
Feb 10 15:21:24 devserver sshd[1036]: Accepted password for k from 192.168.56.1 port 53859 ssh2
Feb 10 15:21:24 devserver sshd[1036]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
Feb 10 15:21:24 devserver sshd[1039]: Accepted password for k from 192.168.56.1 port 53860 ssh2
Feb 10 15:21:24 devserver sshd[1039]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
Feb 10 16:21:32 devserver sshd[4838]: Accepted password for k from 192.168.56.1 port 51430 ssh2
Feb 10 16:21:32 devserver sshd[4838]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
Feb 10 16:21:32 devserver sshd[4840]: Accepted password for k from 192.168.56.1 port 51431 ssh2
Feb 10 16:21:32 devserver sshd[4840]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
Feb 10 16:25:31 devserver sshd[6338]: Accepted password for k from 192.168.56.1 port 62254 ssh2
Feb 10 16:25:31 devserver sshd[6338]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
Feb 10 16:25:32 devserver sshd[6340]: Accepted password for k from 192.168.56.1 port 62255 ssh2
Feb 10 16:25:32 devserver sshd[6340]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
Feb 10 16:28:14 devserver sshd[999]: Received signal 15; terminating.
Feb 10 16:28:14 devserver systemd[1]: Stopping ssh.service - OpenBSD Secure Shell server...
Feb 10 16:28:14 devserver systemd[1]: ssh.service: Deactivated successfully.
Feb 10 16:28:14 devserver systemd[1]: Stopped ssh.service - OpenBSD Secure Shell server.
Feb 10 16:28:14 devserver systemd[1]: ssh.service: Consumed 1.016s CPU time.
Feb 10 16:28:14 devserver systemd[1]: Starting ssh.service - OpenBSD Secure Shell server...
Feb 10 16:28:14 devserver sshd[7361]: Server listening on 0.0.0.0 port 22.
Feb 10 16:28:14 devserver sshd[7361]: Server listening on :: port 22.
Feb 10 16:28:14 devserver systemd[1]: Started ssh.service - OpenBSD Secure Shell server.
Feb 10 17:16:33 devserver sshd[34095]: Accepted password for k from 192.168.56.1 port 63217 ssh2
Feb 10 17:16:34 devserver sshd[34095]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
Feb 10 17:16:34 devserver sshd[34097]: Accepted password for k from 192.168.56.1 port 63218 ssh2
Feb 10 17:16:34 devserver sshd[34097]: pam_unix(sshd:session): session opened for user k(uid=1000) by k(uid=0)
```

## Saving the result
(to prove the task)

```console
echo "=== FAILED LOGINS ===" > ~/log_report.txt
sudo grep -iE "failed|invalid user" /var/log/auth.log | tail -50 >> ~/log_report.txt
echo "" >> ~/log_report.txt
echo "=== SUDO COMMANDS ===" >> ~/log_report.txt
sudo grep "sudo:" /var/log/auth.log | grep "COMMAND" | tail -20 >> ~/log_report.txt
echo "" >> ~/log_report.txt
echo "=== RECENT LOGINS ===" >> ~/log_report.txt
last -20 >> ~/log_report.txt
```

## The log report
```bash
cat ~/log_report.txt
```
```console
k@devserver:~$ cat ~/log_report.txt
=== FAILED LOGINS ===
2026-02-10T18:22:33.658001+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -i failed /var/log/auth.log
2026-02-10T18:22:47.469729+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -iE 'failed|invalid user|authentication failure' /var/log/auth.log
2026-02-10T18:24:20.196389+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -iE 'failed|invalid user|authentication failure' /var/log/auth.log
2026-02-10T18:31:24.579441+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -iE 'failed|invalid user' /var/log/auth.log

=== SUDO COMMANDS ===
2026-02-10T17:27:23.318108+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/chown www-data:www-data /var/www/html/index.html
2026-02-10T17:27:27.489504+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/chmod 644 /var/www/html/index.html
2026-02-10T17:27:33.522669+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl restart nginx
2026-02-10T17:31:21.578612+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/apt update
2026-02-10T17:31:33.136576+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/apt install postgresql postgresql-contrib -y
2026-02-10T17:33:51.098655+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl status postgresql
2026-02-10T17:34:19.371906+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=postgres ; COMMAND=/usr/bin/psql
2026-02-10T17:38:06.226756+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl restart postgresql
2026-02-10T18:14:32.286438+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl status cron
2026-02-10T18:22:33.658001+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -i failed /var/log/auth.log
2026-02-10T18:22:47.469729+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -iE 'failed|invalid user|authentication failure' /var/log/auth.log
2026-02-10T18:24:10.143686+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl -u ssh --no-pager
2026-02-10T18:24:14.613397+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl -u ssh --no-pager
2026-02-10T18:24:20.196389+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -iE 'failed|invalid user|authentication failure' /var/log/auth.log
2026-02-10T18:24:30.113344+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep sudo: /var/log/auth.log
2026-02-10T18:29:20.794803+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/lastb -20
2026-02-10T18:29:25.541905+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl -u ssh --since today --no-pager
2026-02-10T18:30:22.649211+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl -u ssh --since today --no-pager
2026-02-10T18:31:24.579441+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -iE 'failed|invalid user' /var/log/auth.log
2026-02-10T18:31:39.292085+00:00 devserver sudo:        k : TTY=pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep sudo: /var/log/auth.log

=== RECENT LOGINS ===
k        pts/0        192.168.56.1     Tue Feb 10 17:16   still logged in
k        pts/1        192.168.56.1     Tue Feb 10 16:25 - 17:16  (00:50)
k        pts/1        192.168.56.1     Tue Feb 10 16:21 - 16:25  (00:03)
k        pts/0        192.168.56.1     Tue Feb 10 15:21 - 16:27  (01:05)
reboot   system boot  6.8.0-100-generi Tue Feb 10 15:18   still running
k        pts/0        192.168.56.1     Tue Feb 10 15:02 - crash  (00:16)
reboot   system boot  6.8.0-100-generi Tue Feb 10 14:58   still running
reboot   system boot  6.8.0-100-generi Tue Feb 10 14:42 - 14:55  (00:13)
reboot   system boot  6.8.0-100-generi Tue Feb 10 07:45 - 14:39  (06:53)

wtmp begins Tue Feb 10 07:45:42 2026
```


## Extras

### Viewing failed SSH authentications

If you want to see SSH hacking attempts:
```bash
sudo grep "Failed password" /var/log/auth.log | tail -20
```

or:
```bash
sudo grep "authentication failure" /var/log/auth.log
```

### How many times they tried to log in today
```bash
sudo grep "Failed password" /var/log/auth.log | wc -l
```

👉 returns a number.

### Viewing specific IPs
```bash
sudo grep "Failed password" /var/log/auth.log | awk '{print $11}' | sort | uniq -c | sort -nr | head
```

---

## The updated version: the new Ubuntu (`myubuntuserver`)
On the new system some commands work differently. Below are the real results and an explanation of why. <br>

### Diagram: where things are written and which command reads what
```mermaid
flowchart TD
    subgraph SRC["📥 Where the information is written"]
        SSH["🔐 sshd-session<br/>SSH logins and attempts"] --> J["📚 journald"]
        SUD["⚡ sudo"] --> J
        SUD --> AL["📄 /var/log/auth.log"]
        PAM["👤 PAM: successful login"] --> W["🗃️ wtmpdb"]
    end
    J -->|"journalctl -u ssh<br/>grep fail / invalid / denied"| R1["❌ failed logins"]
    J -->|"journalctl _COMM=sudo<br/>grep COMMAND"| R2["⚡ the last 20 sudo commands"]
    W -->|"last -n 10"| R3["✅ login history"]
    R1 --> RP["📋 log_report.txt"]
    R2 --> RP
    R3 --> RP
```
**How to read it:** the same action may be written in several places. sudo is written both to journald and to `/var/log/auth.log`, so both ways work. To find failed SSH attempts, however, only `journalctl -u ssh` will do: we search by the service name (`ssh`), not by the process name (`_COMM=sshd`), because the process is now called `sshd-session` and the `sshd` filter finds nothing. The history of successful logins is somewhere else, in `wtmpdb`, and `last` reads it. At the end all three results are collected into one report (`log_report.txt`). <br>

### 1. Failed logins
**No output:**
```bash
sudo journalctl _COMM=sshd --no-pager | grep -i "failed password\|authentication failure\|invalid user" | tail -n 50
```
This command is empty because on the new Ubuntu the SSH process is now called `sshd-session`, not `sshd`. So the `_COMM=sshd` filter cannot find it. The way out: search by the service name (`-u ssh`): <br>
```bash
sudo journalctl -u ssh --no-pager | grep -i "fail\|invalid\|denied" | tail -n 50
```
```console
Nov 09 22:42:33 myubuntuserver sshd-session[2376]: banner exchange: Connection from 192.168.56.1 port 52754: invalid format
```

**There is no `Failed password` in `/var/log/auth.log`:**
```bash
sudo grep -i "failed password" /var/log/auth.log | tail -n 50
```
```console
2026-11-10T13:17:11.532172+00:00 myubuntuserver sudo: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -i failed password /var/log/auth.log
```
The only line is this command's own run (sudo is always logged). In Task 4 you disabled password login, so password attempts never reach the server. <br>

### 2. Test: logging in with a fake user
From the host: <br>
```bash
ssh wrong_user@192.168.56.10
```
And in the VM again: <br>
```bash
sudo journalctl -u ssh --no-pager | grep -i "fail\|invalid\|denied" | tail -n 50
```
```console
Nov 09 22:42:33 myubuntuserver sshd-session[2376]: banner exchange: Connection from 192.168.56.1 port 52754: invalid format
Nov 10 17:19:08 myubuntuserver sshd-session[7799]: Invalid user wrong_user from 192.168.56.1 port 40994
Nov 10 17:19:08 myubuntuserver sshd-session[7799]: Connection closed by invalid user wrong_user 192.168.56.1 port 40994 [preauth]
```
Now an entry has appeared: `Invalid user wrong_user from 192.168.56.1`. This means the server records every attempt by an unknown user. <br>

### 3. The last 20 sudo commands
```bash
sudo journalctl _COMM=sudo --no-pager | grep "COMMAND" | tail -n 20
```
```console
Nov 10 12:26:25 myubuntuserver sudo[3592]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/nano /etc/nginx/sites-available/mysite
Nov 10 12:26:37 myubuntuserver sudo[3599]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/nano /etc/nginx/sites-available/mgawm
Nov 10 12:26:53 myubuntuserver sudo[3607]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/ln -s /etc/nginx/sites-available/mgawm /etc/nginx/sites-enabled/
Nov 10 12:27:04 myubuntuserver sudo[3615]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/rm -f /etc/nginx/sites-enabled/default
Nov 10 12:27:17 myubuntuserver sudo[3622]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/sbin/nginx -t
Nov 10 12:27:29 myubuntuserver sudo[3629]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl reload nginx
Nov 10 12:36:14 myubuntuserver sudo[3662]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/apt update
Nov 10 12:37:06 myubuntuserver sudo[3763]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/apt install -y postgresql postgresql-contrib
Nov 10 12:39:46 myubuntuserver sudo[6124]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=postgres ; COMMAND=/usr/bin/psql
Nov 10 12:42:11 myubuntuserver sudo[6152]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=postgres ; COMMAND=/usr/bin/psql -c \\l
Nov 10 12:42:32 myubuntuserver sudo[6165]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=postgres ; COMMAND=/usr/bin/psql -c \\l
Nov 10 12:45:09 myubuntuserver sudo[6186]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=postgres ; COMMAND=/usr/bin/psql -c \\l
Nov 10 17:07:56 myubuntuserver sudo[7639]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/timedatectl set-timezone Asia/Tbilisi
Nov 10 17:08:20 myubuntuserver sudo[7655]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/systemctl restart cron
Nov 10 17:15:56 myubuntuserver sudo[7745]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl _COMM=sshd --no-pager
Nov 10 17:16:57 myubuntuserver sudo[7759]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl _COMM=sshd --no-pager
Nov 10 17:17:11 myubuntuserver sudo[7772]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/grep -i failed password /var/log/auth.log
Nov 10 17:18:10 myubuntuserver sudo[7783]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl -u ssh --no-pager
Nov 10 17:19:21 myubuntuserver sudo[7810]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl -u ssh --no-pager
Nov 10 17:20:12 myubuntuserver sudo[7826]: k : TTY=/dev/pts/0 ; PWD=/home/k ; USER=root ; COMMAND=/usr/bin/journalctl _COMM=sudo --no-pager
```
The entry shows **who** (`k`), **from where** (`PWD=/home/k`), **as which user** (`USER=root`/`postgres`) and **what** was run (`COMMAND=...`). The order of the lines shows the whole history: the Nginx configuration, installing PostgreSQL, changing the time zone and searching the logs. <br>

### 4. The number of SSH logins
```bash
sudo journalctl _COMM=sshd --no-pager | grep -c "Accepted"
```
```console
0
```
This `0` does not mean there were no logins. For the same reason (`sshd` ≠ `sshd-session`) the filter cannot find the entries. The correct variant: <br>
```bash
sudo journalctl -u ssh --no-pager | grep -c "Accepted"
```

### 5. `lastb` and `last`
```console
k@myubuntuserver:~$ sudo lastb | head -n 50
sudo: 'lastb': command not found
k@myubuntuserver:~$ last -n 10
Command 'last' not found, but can be installed with:
sudo apt install wtmpdb
```

- `lastb` (the list of failed logins) no longer exists on the new system. We use `journalctl -u ssh` instead (see above).
- `last` (the list of successful logins) has to be installed: `sudo apt install -y wtmpdb`. We added this command to [Task 5](task5.md) together with the other packages. <br>

### 6. Saving the report to a file (to prove the task)
```bash
{
  echo "=== FAILED LOGINS ==="
  sudo journalctl -u ssh --no-pager | grep -i "fail\|invalid\|denied" | tail -n 50
  echo ""
  echo "=== SUDO COMMANDS ==="
  sudo journalctl _COMM=sudo --no-pager | grep "COMMAND" | tail -n 20
  echo ""
  echo "=== RECENT LOGINS ==="
  last -n 20
} > ~/log_report.txt
```
```bash
cat ~/log_report.txt
```
`last` works only after `wtmpdb` is installed. Its result (the login history): <br>
```console
k@myubuntuserver:~$ last -n 10
k        pts/0        192.168.56.1     Tue Nov 10 10:43 - still logged in
k        pts/0        192.168.56.1     Mon Nov  9 23:15 - still logged in
k        pts/0        192.168.56.1     Mon Nov  9 23:08 - still logged in
k        pts/0        192.168.56.1     Mon Nov  9 23:06 - still logged in
k        pts/0        192.168.56.1     Mon Nov  9 23:05 - still logged in
k        pts/0        192.168.56.1     Mon Nov  9 23:00 - still logged in
k        pts/0        192.168.56.1     Mon Nov  9 22:53 - still logged in
k        pts/1        192.168.56.1     Mon Nov  9 22:48 - still logged in
k        pts/0        192.168.56.1     Mon Nov  9 22:44 - still logged in

wtmpdb begins Mon Nov  9 22:44:22 2026
```
All logins come from `192.168.56.1` (the host) and belong only to user `k`. No unknown user or IP appears, i.e. there was no unauthorised access. <br>
