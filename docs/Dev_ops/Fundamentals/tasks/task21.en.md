# Task 21 — Disk Space Management



## Architecture

```mermaid
flowchart TD
    DISK["💾 Disk Space — 23.4GB"]

    subgraph ANALYSIS["🔍 Analysis"]
        DU["du -ah /\nfinding the big directories"]
        DF["df -h\nchecking the free space"]
    end

    subgraph CLEANUP["🧹 Cleanup"]
        FIND["find ... -mtime +30 -delete\ndeleting old files"]
        JOURNAL["journalctl --vacuum-time=2d\ncleaning the system logs"]
        APT["apt autoremove / clean\ndeleting the APT cache"]
    end

    DISK --> ANALYSIS
    ANALYSIS -->|"identifying the problems"| CLEANUP
    CLEANUP -->|"df -h — checking the result"| DISK
```


## Analysing disk usage

### The top 10 biggest directories/files

Finding the biggest directories.
Before you delete anything, you have to find out where the large "hidden" files are. The du (Disk Usage) command is used for this.

```bash
sudo du -ah / | sort -rh | head -n 10
```

| Flag | Purpose |
|-------|-------------|
| `-a` | all files and directories (not only directories) |
| `-h` | a human-readable format (GB, MB, KB) |
| `sort -rh` | sorting by size, from big to small |
| `head -n 10` | only the first 10 results |

```
9.6G    /
4.1G    /swap.img
3.7G    /usr
2.1G    /usr/lib
1.8G    /var
1.4G    /var/lib
606M    /var/lib/containerd
557M    /usr/lib/firmware
556M    /usr/libexec
497M    /var/lib/docker
```

### What this data tells us

Of the server's 23.4GB disk, 9.6GB is used. This is how it is distributed:

| What | Size | Explanation |
|----|------|-----------|
| `/swap.img` | 4.1G | the swap file — an "extension" of RAM on the disk |
| `/usr/lib` | 2.1G | system libraries and packages |
| `/var/lib/containerd` | 606M | the Docker container runtime's data |
| `/usr/lib/firmware` | 557M | hardware firmware files |
| `/var/lib/docker` | 497M | Docker images, volumes, layers |

> 💡 The `/proc/...` errors are normal — it is a virtual file system, and processes change while `du` is running.

The size of the biggest directories
```console
k@devserver:~$ sudo du -ah / | sort -rh | head -n 10
du: cannot access '/proc/147776/task/148287/fd/120': No such file or directory
du: cannot access '/proc/147776/task/148287/fdinfo/122': No such file or directory
du: cannot access '/proc/147776/task/148298/fd/133': No such file or directory
du: cannot access '/proc/158262/task/158262/fd/4': No such file or directory
du: cannot access '/proc/158262/task/158262/fdinfo/4': No such file or directory
du: cannot access '/proc/158262/fd/3': No such file or directory
du: cannot access '/proc/158262/fdinfo/3': No such file or directory
du: cannot access '/proc/158332': No such file or directory
9.6G    /
4.1G    /swap.img
3.7G    /usr
2.1G    /usr/lib
1.8G    /var
1.4G    /var/lib
606M    /var/lib/containerd
557M    /usr/lib/firmware
556M    /usr/libexec
497M    /var/lib/docker
```




## Finding and deleting old files

### Look first (for safety)

```bash
sudo find /var/log -type f -mtime +30
```

```
/var/log/bootstrap.log
/var/log/btmp
/var/log/faillog
/var/log/landscape/sysinfo.log
```

| Flag | Purpose |
|-------|-------------|
| `-type f` | only files (not directories) |
| `-mtime +30` | files that have not changed for more than 30 days |

### Then delete

```bash
sudo find /var/log -type f -mtime +30 -delete
```

> ⚠️ **Always run it first without `-delete`** to see what will be deleted. The `-delete` flag is irreversible — there is no Recycle Bin.

```console
k@devserver:~$ sudo find /var/log -type f -mtime +30
/var/log/bootstrap.log
/var/log/btmp
/var/log/faillog
/var/log/landscape/sysinfo.log
```

```bash
sudo find /var/log -type f -mtime +30 -delete
```

## Cleaning the system logs (journald)

systemd-journald is Ubuntu's logging system. Over time the logs take up a lot of space.

### By time

```bash
sudo journalctl --vacuum-time=2d
```

Keeps only the last 2 days of logs and deletes the rest.

### By size

```bash
sudo journalctl --vacuum-size=500M
```

Shrinks the logs to 500MB, deleting from the oldest.

> 💡 To see the current size of the logs: `journalctl --disk-usage`

---


## Cleaning the APT cache

After installing packages, the `.deb` files stay in the cache. Also, packages installed as dependencies may no longer be needed.

```bash
sudo apt-get autoremove    # delete unused packages
sudo apt-get clean         # delete the downloaded .deb files
```

| Command | What it does |
|----------|-------------|
| `autoremove` | deletes packages that were installed as another package's dependency and are no longer needed |
| `clean` | deletes every downloaded `.deb` file from `/var/cache/apt/archives/` |

> 💡 `apt-get autoclean` — the "soft" version of `clean`: it deletes only outdated `.deb` files and keeps the current ones.

---


## Checking the result

```bash
df -h
```

| Flag | Purpose |
|-------|-------------|
| `-h` | a human-readable format |

`df` shows the total/used/free space of every mounted file system.

---

## Summary of useful commands

| Task | Command |
|---------|----------|
| Free space | `df -h` |
| Finding the big directories | <code>sudo du -ah / &#124; sort -rh &#124; head -n 10</code> |
| The size of a specific directory | `du -sh /var/log` |
| Finding old files | `sudo find /path -type f -mtime +30` |
| Deleting old files | `sudo find /path -type f -mtime +30 -delete` |
| Cleaning the logs (by time) | `sudo journalctl --vacuum-time=2d` |
| Cleaning the logs (by size) | `sudo journalctl --vacuum-size=500M` |
| Viewing the size of the logs | `journalctl --disk-usage` |
| Deleting the APT cache | `sudo apt-get clean` |
| Unused packages | `sudo apt-get autoremove` |

---

## In conclusion

### The "look first, then delete" principle

In Linux deletion is irreversible. `find ... -delete`, `rm -rf` — none of them has a Recycle Bin. So we always act in two steps: first we look at what will be deleted, then we delete.

### The swap file

On our server the biggest file is `/swap.img` (4.1GB). Swap is a part of the disk that the system uses instead of RAM when memory runs short. With 7.76GB of RAM and 9.8% usage the swap is practically unused, but deleting it is not recommended.

### Proactive vs reactive management

In this task we cleaned the disk by hand. On a production server this should be automated — for example with a cron job that deletes old logs periodically, or with logrotate, which controls the size of log files. Netdata (Task 20) can send an alert when the disk usage approaches a critical threshold.

---

## The updated version: disk cleanup on the new VM

**The goal:** find the biggest directories and safely clean up old logs/files. The rule: **first we look, then we delete.**

```mermaid
flowchart TD
    A["df -h / df -i<br>enough space and inodes?"] --> B["du --max-depth=1<br>which directory is big"]
    B --> C["find -size +50M<br>which file is big"]
    C --> D["find -mtime +30 -print<br>only show"]
    D --> E{"is the file ours<br>and rotated by nobody?"}
    E -->|"yes"| F["-delete / logrotate / cron"]
    E -->|"no: btmp, sysstat,<br>system logs"| G["we leave it alone"]
    F --> H["df -h /<br>checking the result"]
```

### 1. How much is used
```text
$ df -h /
/dev/mapper/ubuntu--vg-ubuntu--lv   12G  4.3G  6.4G  40% /

$ df -i /
Inodes  IUsed  IFree IUse%
753664 123401 630263   17%
```
`df -h` counts space, while `df -i` counts inodes (the limit on the number of files). A disk can be "full" even with space left, if there are a great many small files. Here both are fine.

### 2. What is taking the space
```text
$ sudo du -xh / --max-depth=1 2>/dev/null | sort -rh | head -n 10
4.3G    /
3.0G    /usr
1.3G    /var
6.8M    /etc
500K    /home

$ sudo du -xh /var/lib --max-depth=1 2>/dev/null | sort -rh | head -n 6
1.1G    /var/lib
625M    /var/lib/containerd
157M    /var/lib/apt
121M    /var/lib/snapd
63M     /var/lib/postgresql
47M     /var/lib/docker
```

| Command | Why |
|----------|-------|
| `du -xh / --max-depth=1` | `-x` does not cross into other disks, `--max-depth=1` shows only the first-level directories |
| `sort -rh` | `-h` sorts human-readable sizes (`4.3G`, `47M`) correctly, `-r` from big to small |
| drilling down into the big directory | `/` → `/var` → `/var/lib` → `containerd`: two or three commands find the cause |

`/usr` (3.0G) is the system's programs, and we leave it alone. `/var/lib/containerd` (625M) is Docker's images. `/var/log` is only 46M, so the logs are not the problem.

### 3. The biggest files
```bash
sudo find / -xdev -type f -size +50M -exec ls -lh {} \; 2>/dev/null | awk '{print $5, $9}' | sort -rh | head
```
Top: `libLLVM.so` (133-171M), `dockerd` (81M), apt's package lists (74M). All of these are normal system files.

### 4. "Older than 30 days": show first
```text
$ sudo find /var/log -type f -mtime +30 -print
/var/log/btmp
/var/log/bootstrap.log
/var/log/landscape/sysinfo.log
/var/log/sysstat/sa26
```
**We did not delete these files**, because "old" does not always mean "unneeded":

| File | Why we do not delete it |
|-------|----------------|
| `btmp` | the log of failed logins (for the audit in Task 13/23). In our case it is 0 bytes, i.e. there were no failed logins |
| `bootstrap.log` | the installation record (86K), useful for diagnostics |
| `sysstat/sa26` | `sysstat` rotates these files itself |
| `landscape/sysinfo.log` | `logrotate` takes care of it |

!!! warning "The rule"
    Older than 30 days ≠ safe to delete. We delete only what is the output of our own scripts and what nobody is responsible for trimming automatically.

### 5. A safe test on artificial files
```text
$ mkdir -p ~/disk-test
$ touch -d "45 days ago" ~/disk-test/old1.log ~/disk-test/old2.log
$ touch ~/disk-test/new.log
$ ls -l ~/disk-test
-rw-rw-r-- 1 k k 0 Nov 15 23:47 new.log
-rw-rw-r-- 1 k k 0 Oct  1 23:47 old1.log
-rw-rw-r-- 1 k k 0 Oct  1 23:47 old2.log

$ find ~/disk-test -type f -mtime +30 -print
/home/k/disk-test/old1.log
/home/k/disk-test/old2.log

$ find ~/disk-test -type f -mtime +30 -delete
$ ls -l ~/disk-test
-rw-rw-r-- 1 k k 0 Nov 15 23:47 new.log
```
`touch -d "45 days ago"` makes a file artificially "old". The first `find ... -print` shows what will be deleted, and the second, with the same filter, does the `-delete`: only `new.log` remained.

### 6. The real cleanup
| Command | Result |
|----------|--------|
| `sudo journalctl --vacuum-time=30d` | `freed 0B`: the journal is only 40M and nothing is older than 30 days |
| `sudo apt clean` | 4.3G → **4.1G** (~200 MB freed) |
| `sudo apt autoremove --dry-run` | `Removing: 0`: there are no unneeded packages |
| `docker system df` | `RECLAIMABLE 653.3MB (99%)` gives a false impression: 3 of the 4 images are in use, and the figure counts almost all of them |
| `docker images` → `docker rmi hello-world` | the only unused image was deleted (25.9 kB) |

!!! danger "Why we did not run `docker system prune -a`"
    `prune -a` deletes every unused image, and `volume prune` deletes volumes too (including our DB's `pgdata`, if the container is stopped). So we delete only a specific one (`docker rmi name`).

### 7. Automatic cleanup
**Log rotation (`logrotate`)** for our logs: <br>
```text
/home/k/deploy-docker-app.log /home/k/backups/cron.log {
    su k k
    weekly
    rotate 4
    compress
    missingok
    notifempty
}
```

| Directive | Why |
|-----------|-------|
| `su k k` | the files belong to user `k`, while `logrotate` runs as root and would otherwise refuse |
| `weekly` + `rotate 4` | a new file every week; 4 old archives are kept, and the oldest of five is deleted |
| `compress` | old logs are compressed |
| `missingok` | `cron.log` does not exist yet, so this gives no error |
| `notifempty` | does not rotate an empty log |

`sudo logrotate -d /etc/logrotate.d/mydevops` (debug, changes nothing) shows `considering log /home/k/deploy-docker-app.log` and `cron.log does not exist -- skipping`, without errors. <br>

**Deleting backups older than 30 days** (cron, every day at 03:30, after the backup at 03:00): <br>
```text
30 3 * * * find /home/k/backups -name 'app_db_*.tar.gz' -type f -mtime +30 -delete
```
The name pattern `'app_db_*.tar.gz'` restricts the deletion to our backups only. The preliminary `find ... -print` is empty for now (our backups are 5 days old). Both cron lines show in `crontab -l`. <br>

### The result
| | Before | After |
|--|------|------|
| `df -h /` Used | 4.3G | 4.1G |
| Avail | 6.4G | 6.6G |
| Use% | 40% | 39% |
