# Task 12 — Cron Automation

## Crontab
Let's open it
```bash
crontab -e
```
and add this line at the end of the file:
```
0 3 * * * /home/$USER/db_backup.sh >> /home/$USER/backups/cron.log 2>&1
```

## Explanation

**`0 3 * * *` means 3:00:**
```
0 3 * * *
│ │ │ │ │
│ │ │ │ └── day of the week (any)
│ │ │ └──── month (any)
│ │ └────── day (any)
│ └──────── hour → 3:00 AM
└────────── minute → 00
```

On the first run you choose one of the text editors:
```
k@devserver:~$ crontab -e
no crontab for k - using an empty one

Select an editor.  To change later, run 'select-editor'.
  1. /bin/nano        <---- easiest
  2. /usr/bin/vim.basic
  3. /usr/bin/vim.tiny
  4. /bin/ed

Choose 1-4 [1]: 1
crontab: installing new crontab
```

## Checking
```bash
crontab -l
```
```console
# Edit this file to introduce tasks to be run by cron.
#
# Each task to run has to be defined through a single line
# indicating with different fields when the task will be run
# and what command to run for the task
#
# To define the time you can provide concrete values for
# minute (m), hour (h), day of month (dom), month (mon),
# and day of week (dow) or use '*' in these fields (for 'any').
#
# Notice that tasks will be started based on the cron's system
# daemon's notion of time and timezones.
#
# Output of the crontab jobs (including errors) is sent through
# email to the user the crontab file belongs to (unless redirected).
#
# For example, you can run a backup of all your user accounts
# at 5 a.m every week with:
# 0 5 * * 1 tar -zcf /var/backups/home.tgz /home/
#
# For more information see the manual pages of crontab(5) and cron(8)
#
# m h  dom mon dow   command

0 3 * * * /home/$USER/db_backup.sh >> /home/$USER/backups/cron.log 2>&1
```

## Checking the status
```bash
sudo systemctl status cron
```
```console
[sudo] password for k:
● cron.service - Regular background program processing daemon
     Loaded: loaded (/usr/lib/systemd/system/cron.service; enabled; preset: enabled)
     Active: active (running) since Tue 2026-02-10 15:21:14 UTC; 2h 53min ago
       Docs: man:cron(8)
   Main PID: 965 (cron)
      Tasks: 1 (limit: 9436)
     Memory: 456.0K (peak: 2.2M)
        CPU: 712ms
     CGroup: /system.slice/cron.service
             └─965 /usr/sbin/cron -f -P

Feb 10 17:35:01 devserver CRON[42903]: pam_unix(cron:session): session closed for user root
Feb 10 17:45:01 devserver CRON[46291]: pam_unix(cron:session): session opened for user root(uid=0) by root(uid=0)
Feb 10 17:45:01 devserver CRON[46292]: (root) CMD (command -v debian-sa1 > /dev/null && debian-sa1 1 1)
Feb 10 17:45:01 devserver CRON[46291]: pam_unix(cron:session): session closed for user root
Feb 10 17:55:01 devserver CRON[49630]: pam_unix(cron:session): session opened for user root(uid=0) by root(uid=0)
Feb 10 17:55:01 devserver CRON[49631]: (root) CMD (command -v debian-sa1 > /dev/null && debian-sa1 1 1)
Feb 10 17:55:01 devserver CRON[49630]: pam_unix(cron:session): session closed for user root
Feb 10 18:05:01 devserver CRON[52978]: pam_unix(cron:session): session opened for user root(uid=0) by root(uid=0)
Feb 10 18:05:01 devserver CRON[52979]: (root) CMD (command -v debian-sa1 > /dev/null && debian-sa1 1 1)
Feb 10 18:05:01 devserver CRON[52978]: pam_unix(cron:session): session closed for user root
```

## Testing
```Bash
~/db_backup.sh
cat ~/backups/cron.log
```

!!! quote "The log file"
    cron.log is created only when cron runs the script (at 3:00 AM). When run by hand, the log appeared directly in the terminal

---

## The updated version: `backup-db.sh` (Task 11's new script)
In Task 11 we moved the script to `~/scripts/backup-db.sh`, so the cron line must point to it too. <br>

### Diagram: who does what
```mermaid
flowchart TD
    TZ["🕐 Time zone<br/>UTC → Asia/Tbilisi"] -.->|"decides<br/>which 03:00"| CR
    CR["⏰ cron daemon"] -->|"0 3 * * *"| SC["📜 backup-db.sh"]
    SC --> BK["📦 ~/backups/<br/>app_db_...tar.gz"]
    SC -->|">> cron.log 2>&1"| LG["📝 cron.log<br/>output and errors"]
```
**How to read it:** cron is just a "clock": it compares the time with the crontab line, and when `0 3 * * *` matches, it runs the script. The main work is done by the script (Task 11); cron only calls it on time. `>> cron.log 2>&1` writes both the script's output and its errors to a file, because there is no screen in cron and otherwise an error would stay invisible. The dashed arrow shows the time zone: it changes **which** 03:00 it will be. In UTC that is 07:00 in Tbilisi; with `Asia/Tbilisi` it is a real 03:00. <br>

### 1. The time zone
cron works on the server's time. The default in the VM is `UTC`, while Tbilisi is +4 hours, so `0 3 * * *` in UTC would be 07:00 in Tbilisi. Changing the zone: <br>
```bash
timedatectl | grep "Time zone"
```
```console
                Time zone: Etc/UTC (UTC, +0000)
```
```bash
sudo timedatectl set-timezone Asia/Tbilisi
```
```bash
sudo systemctl restart cron
```
Now `0 3 * * *` is 03:00 Tbilisi time. <br>

### 2. Checking cron
```bash
systemctl is-active cron
```
```console
active
```

### 3. Adding the job
```bash
crontab -e
```
At the end of the file (one line, with no other text): <br>
```text
0 3 * * * /home/k/scripts/backup-db.sh >> /home/k/backups/cron.log 2>&1
```

- `/home/k/...` is a full path. We did not use `~` or `$HOME` in the cron line, because the environment is minimal and a full path is safe
- `>> cron.log 2>&1` writes both the script's output and its errors to the file

### 4. The result
```bash
crontab -l | cat -n
```
```console
    22  # m h  dom mon dow   command
    23  0 3 * * * /home/k/scripts/backup-db.sh >> /home/k/backups/cron.log 2>&1
```
The line shows in `crontab -l`, i.e. the job is installed and the backup will be created automatically every day at 03:00. <br>

### Error: `bad minute`
```console
"/tmp/crontab.q1zShK/crontab":23: bad minute
errors in crontab file, can't install.
Do you want to retry the same edit? (y/n)
```
This means that cron does not understand the given line (here line 23). The usual causes: <br>

- extra text got into the line while copying (for example \`\`\`, the word `text`, an explanation)
- extra characters or spaces at the start of the line
- the line is broken into several lines

The fix: type `y`, delete the problematic line, write one clean line in the `0 3 * * * ...` format and save. On success `crontab -l` shows the line. <br>

!!! info "Testing"
    cron.log and a new backup appear only when cron runs the script for the first time (at 03:00). The script also works correctly by hand (Task 11), and the presence of the line in `crontab -l` proves that the scheduling is active.
