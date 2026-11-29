# The Linux file system hierarchy (FHS)

This page explains **what is stored where** in Linux, and why. In DevOps we need this every day: to find logs, configuration, data and temporary files, to plan backups and to diagnose problems. The examples use our VM (Ubuntu Server, `myubuntuserver`) and the tasks we carried out on it.

!!! info "How to read this page"
    **"Typical output"** means a picture of what the result looks like on most Debian/Ubuntu-like systems. **"From our VM"** or **"from the host"** is the output of a command that was actually run (at the time of writing the host is Linux Mint). The real outputs are taken from Tasks 20-23.

## 1. Introduction

### What is the Linux file system hierarchy
In Linux everything lives in a single **directory tree**. The root of the tree is `/` (the root directory), and every other file and directory sits below it. Unlike Windows, there are no separate drives (`C:`, `D:`): a second disk, a USB stick or a network folder is simply **attached** (mounted) to some directory and becomes part of this tree.

```mermaid
flowchart TD
    A["Physical disk /dev/sda<br>root file system"] -->|"mount"| R["/"]
    B["/dev/sda2<br>separate disk or partition"] -->|"mount"| BOOT["/boot"]
    C["tmpfs<br>RAM"] -->|"mount"| TMP["/tmp"]
    D["procfs<br>virtual view of the kernel"] -->|"mount"| PROC["/proc"]
    R --- BOOT
    R --- TMP
    R --- PROC
```
On our VM `/boot` is a different partition (`/dev/sda2`), and `/tmp` is a `tmpfs` that lives in RAM. For the user, it is all part of one tree. The advantage is that adding or replacing a disk does not change the programs: they use paths (`/var/lib/...`) and do not care which disk they are on.

### What is the FHS
The **FHS (Filesystem Hierarchy Standard)** is a standard that describes **which type of files belongs in which directory**. It is maintained by the Linux Foundation (the current version is 3.0, since 2015). The goal is uniformity: the administrator, the programs and the package manager know in advance that the configuration is in `/etc`, the logs in `/var/log` and so on, whatever the distribution. The FHS is a **recommendation**, and distributions follow it with small differences (see [below](#fhs-tree)). Local documentation: `man hier` and `man file-hierarchy` (the systemd description).

### `/` and `/root` are not the same thing
| | `/` | `/root` |
|--|-----|---------|
| What it is | the **root** of the whole file system (root directory) | the personal (home) directory of the **root user** |
| Path | `/` | `/root` |
| Who can enter | everyone (with read permission) | only root (`drwx------`) |
| Analogy | `/home/k` is user `k`'s directory | `/root` is root's "home", but it is not placed in `/home` |

`/root` is kept separate from `/home` so that root can work even when `/home` is on another disk and fails to mount.

## 2. The full tree { #fhs-tree }

```text
/
├── bin  -> usr/bin          # symbolic link (usr-merge)
├── boot/                    # kernel, initramfs, bootloader
├── dev/                     # device files (devtmpfs)
├── etc/                     # system configuration
├── home/                    # users' directories
├── lib  -> usr/lib          # symbolic link (usr-merge)
├── lib64 -> usr/lib64       # symbolic link (usr-merge)
├── media/                   # removable media (automatic mount)
├── mnt/                     # temporary manual mount
├── opt/                     # add-on (third-party) software
├── proc/                    # process and kernel information (procfs)
├── root/                    # the root user's directory
├── run/                     # temporary data of the running system (tmpfs)
├── sbin -> usr/sbin         # symbolic link (usr-merge)
├── srv/                     # data served by this system
├── sys/                     # kernel objects (sysfs)
├── tmp/                     # temporary files
├── usr/                     # programs, libraries, shared data
│   ├── bin/                 # commands
│   ├── sbin/                # administrative commands
│   ├── include/             # C/C++ header files
│   ├── lib/                 # libraries and internal binaries
│   ├── local/               # programs installed by hand by the administrator
│   └── share/               # architecture-independent data
└── var/                     # variable data
    ├── cache/               # regenerable cache
    ├── lib/                 # program state
    ├── log/                 # logs
    ├── spool/               # queues (cron, mail, print)
    └── tmp/                 # temporary files that survive a reboot
```

!!! warning "Not exactly like this on every distribution"
    The tree is a **typical** picture, not a fixed rule. A real system may contain other directories too, or some of the ones listed here may differ:

    - `/bin`, `/sbin`, `/lib`, `/lib64` are symbolic links to directories inside `/usr`; this is the result of the **usr-merge** (see [below](#usr-merge)). On old or minimal distributions they are ordinary directories.
    - On the host (Linux Mint 22) there are additionally `lib32 -> usr/lib32`, `cdrom`, `swapfile` and the transitional directories `bin.usr-is-merged`, `sbin.usr-is-merged`, `lib.usr-is-merged`, which are leftovers of Debian's usr-merge migration. On Ubuntu Server you often find `/swap.img` instead of `swapfile`.
    - `lost+found/` (ext4's recovered files) exists on every ext file system and does not appear in the main FHS tree.
    - **NixOS** and **Guix** do not follow the FHS in general (programs live in `/nix/store`). In Arch and Fedora, `/usr/sbin` itself is a symbolic link to `/usr/bin`.

### usr-merge
<a id="usr-merge"></a>
Historically `/bin`, `/sbin` and `/lib` held the programs essential for booting the system, while `/usr` was often on a **separate disk** and not yet available at the start of the boot. Today `initramfs` solves this problem, and the split loses its point. The **usr-merge** unites both places: the old directories move into `/usr`, and the old paths (`/bin`, `/sbin`, `/lib`, `/lib64`) remain as symbolic links for compatibility. As a result `#!/bin/bash` scripts keep working, while the files are stored in one place (`/usr`), which makes backups, upgrades and a read-only `/usr` easier. Today most distributions use it (Debian 12+, Ubuntu, Fedora, Arch and others).

```mermaid
flowchart LR
    A["/bin"] -.->|"symlink"| A2["/usr/bin"]
    B["/sbin"] -.->|"symlink"| B2["/usr/sbin"]
    C["/lib"] -.->|"symlink"| C2["/usr/lib"]
    D["/lib64"] -.->|"symlink"| D2["/usr/lib64"]
    E["/var/run"] -.->|"symlink"| E2["/run"]
    F["/var/lock"] -.->|"symlink"| F2["/run/lock"]
```
Actually checked on the host: <br>
```text
$ readlink /bin /sbin /lib /lib64 /var/run
usr/bin
usr/sbin
usr/lib
usr/lib64
/run
$ readlink -f /bin
/usr/bin
```

## 3. Detailed reference

For every directory there are the same five questions: **purpose**, **contents**, **examples**, **data type** (persistent, temporary or virtual) and **administration notes**.

### `/` (root directory)
| | |
|--|--|
| Purpose | the starting point of the whole tree; every other file system is mounted on it or below it |
| Contents | almost only the directories described above and mount points; personal files do not go here |
| Examples | `/etc`, `/var`, `/home`, `/usr`, `/boot` |
| Type | persistent (a physical file system; on our VM LVM: `/dev/mapper/ubuntu--vg-ubuntu--lv`, 12G) |
| Administration | the root file system must be available at boot; if it fills up, the system cannot work (`df -h /`, Task 21); permissions `0755 root:root` |

### `/bin`
| | |
|--|--|
| Purpose | the basic commands that every user needs (strictly: those essential for booting and recovery) |
| Contents | `ls`, `cp`, `mv`, `cat`, `bash`, `grep` |
| Examples | `/bin/ls`, `/bin/bash` |
| Type | persistent; with usr-merge it is a symbolic link to `/usr/bin` |
| Administration | the programs are managed by the package manager (`apt`); we do not change them by hand. `file -L /bin/ls` shows that it is an ELF 64-bit program |

### `/boot`
| | |
|--|--|
| Purpose | the files needed to boot the operating system |
| Contents | the Linux kernel (`vmlinuz-*`), `initrd.img-*` (initramfs), the bootloader (GRUB) configuration; on UEFI systems `/boot/efi` |
| Examples | `/boot/vmlinuz-6.x.x-generic`, `/boot/grub/grub.cfg` |
| Type | persistent; often a separate partition (on our VM `/dev/sda2`, 2.0G, 6% used) |
| Administration | old kernel versions pile up and fill the partition: `sudo apt autoremove` cleans them; do not delete the files by hand, or you may lose the ability to boot |

### `/dev`
| | |
|--|--|
| Purpose | the **file interface** of devices: hardware and virtual devices appear as files |
| Contents | block devices (disks) and character devices (terminals, pseudo-devices) |
| Examples | `/dev/sda` (a disk), `/dev/sda2` (a partition), `/dev/null` (swallows everything), `/dev/zero` (a stream of zeros), `/dev/random`, `/dev/tty`, `/dev/shm` (files held in memory) |
| Type | **virtual**: the `devtmpfs` file system, filled at startup by the kernel and `udev`; nothing is stored on disk |
| Administration | `/dev/sdX` can change (it depends on the order in which disks are detected), so `UUID` is better in `fstab`; `dd of=/dev/sdX` **wipes the disk** |

### `/etc`
| | |
|--|--|
| Purpose | the **configuration** of the system and the services, specific to this machine (host-specific) |
| Contents | mostly text configuration files, not binaries |
| Examples | from our tasks: `/etc/nginx/`, `/etc/ssh/sshd_config.d/10-hardening.conf`, `/etc/fail2ban/jail.local`, `/etc/netplan/`, `/etc/ssl/`, `/etc/chrony/conf.d/makestep.conf`, `/etc/logrotate.d/mydevops`, `/etc/fstab`, `/etc/hosts` |
| Type | persistent, text |
| Administration | **the most important directory for backups** (Task 24). Keep the old version before changing anything; after the change check the syntax (`nginx -t`, `sshd -t`) and only then restart. `etckeeper` can keep a history of changes |

### `/home`
| | |
|--|--|
| Purpose | the personal directories of ordinary users (`/home/<name>`) |
| Contents | the user's files, projects, hidden configuration (`.ssh/`, `.bashrc`, `.config/`) |
| Examples | `/home/k` (our scripts, `docker-app`, `backups`, `.ssh/authorized_keys`) |
| Type | persistent, often a separate partition |
| Administration | `~` means the current user's directory; `700` on `~/.ssh`, `600` on the keys; when the disk runs out, this is mostly where the users' data shows up (`du -sh /home/*`) |

### `/lib`
| | |
|--|--|
| Purpose | the **shared libraries** essential for the programs in `/bin` and `/sbin`, and the kernel modules |
| Contents | `.so` files, `/lib/modules/<kernel version>/` |
| Examples | `/lib/modules/` (drivers) |
| Type | persistent; with usr-merge it is a symbolic link to `/usr/lib` |
| Administration | deleting libraries by hand breaks programs; the package manager takes care of compatibility |

### `/lib64`
| | |
|--|--|
| Purpose | 64-bit libraries (in the FHS, `/lib<qual>` is for alternative formats; on x86-64 that is `lib64`) |
| Contents | first of all the **dynamic loader** `ld-linux-x86-64.so.2` |
| Examples | `/lib64/ld-linux-x86-64.so.2`; `file -L /bin/ls` shows `interpreter /lib64/ld-linux-x86-64.so.2` |
| Type | persistent; with usr-merge it is a symbolic link to `/usr/lib64` |
| Administration | in some distributions (Debian/Ubuntu multiarch) the libraries are in `/usr/lib/x86_64-linux-gnu/`, and `/lib64` holds only the loader; it is not the same on every distribution |

### `/media`
| | |
|--|--|
| Purpose | the place where **removable media** are mounted automatically (USB, CD) |
| Contents | subdirectories created by the desktop environment/`udisks`: `/media/<user>/<LABEL>` |
| Examples | `/media/k/USB_DISK` |
| Type | temporary mount points (usually empty on a server) |
| Administration | `umount` before removing safely; rarely used on servers |

### `/mnt`
| | |
|--|--|
| Purpose | for file systems mounted temporarily **by hand by the administrator** |
| Contents | usually empty |
| Examples | `sudo mount /dev/sdb1 /mnt`, network NFS/SMB |
| Type | a temporary mount point |
| Administration | the difference from `/media`: `/media` is automatic, `/mnt` is manual; for a permanent mount `/etc/fstab` and a dedicated directory are better |

### `/opt`
| | |
|--|--|
| Purpose | **self-contained add-on programs** (add-on application software) with their own structure |
| Contents | one program per directory: `/opt/<vendor>/<program>/` |
| Examples | `/opt/google/chrome`; on the host, programs that come as a `.deb` or an archive |
| Type | persistent |
| Administration | the difference from `/usr/local`: `/opt` keeps the whole program in one place (bin, lib, data), while `/usr/local` spreads programs across the system structure (`bin/`, `lib/`). According to the FHS the configuration goes in `/etc/opt/` and the data in `/var/opt/`. It has to be added to `PATH` by hand |

### `/proc`
| | |
|--|--|
| Purpose | a **virtual view of the kernel and the processes** (procfs) |
| Contents | numbered directories (one per process: `/proc/<PID>/`) and kernel information files |
| Examples | `/proc/cpuinfo`, `/proc/meminfo`, `/proc/loadavg` (load average, Task 20), `/proc/uptime`, `/proc/mounts`, `/proc/<PID>/cmdline`, `/proc/self` (your own process), `/proc/sys/` (kernel parameters, `sysctl`) |
| Type | **virtual**: not on disk, the files have size 0 and are produced when read; available in a running system |
| Administration | reading is safe; writing into `/proc/sys` changes the kernel's behaviour (`sysctl`), so be careful. `/proc/<PID>/` disappears when the process ends |

### `/root`
| | |
|--|--|
| Purpose | the home directory of the **root user** (not the tree's root `/`) |
| Contents | root's personal files and configuration |
| Examples | `/root/.bashrc`, `/root/.ssh/` |
| Type | persistent, permissions `drwx------` (root only) |
| Administration | on our VM root is locked (`passwd -S root` → `L`) and `sudo` is used for work; `/root` is separate from `/home` so that root has its own directory at boot even if `/home` is not mounted yet |

### `/run`
| | |
|--|--|
| Purpose | the temporary data of the **running system** since boot: PID files, sockets, locks |
| Contents | `*.pid`, Unix sockets, `/run/user/<UID>/`, `/run/lock/` |
| Examples | `/run/docker.sock`, `/run/sshd.pid`, `/run/user/1000`, `/run/systemd/resolve/` |
| Type | **temporary**: `tmpfs`, in RAM, emptied at every boot |
| Administration | in the past `/var/run` served this purpose. FHS 3.0 officially introduced `/run`, and `/var/run` is a **compatibility symbolic link** to `/run` (`/var/run -> /run`), `/var/lock -> /run/lock`. Nothing that must survive a reboot belongs here |

### `/sbin`
| | |
|--|--|
| Purpose | **system administration** commands (traditionally for root) |
| Contents | `fdisk`, `mkfs`, `ip`, `reboot`, `fsck`, `ufw` |
| Examples | `/sbin/reboot`, `/usr/sbin/ufw` |
| Type | persistent; with usr-merge it is a symbolic link to `/usr/sbin` |
| Administration | ordinary users often do not have it in `PATH`; hence `sudo` or the full path |

### `/srv`
| | |
|--|--|
| Purpose | **data served by this system** (web, FTP, rsync, git) |
| Contents | the services' data, e.g. `/srv/www`, `/srv/ftp` |
| Examples | `/srv/www/example.com` |
| Type | persistent |
| Administration | the FHS recommends it for web files, but **on Debian/Ubuntu Nginx and Apache use `/var/www/`**, which is why our site is in `/var/www/mgawm` too. An empty `/srv` is normal |

### `/sys`
| | |
|--|--|
| Purpose | a **virtual view of kernel objects** (sysfs): devices, drivers, subsystems |
| Contents | hierarchical directories; a file = one parameter |
| Examples | `/sys/class/net/` (network interfaces), `/sys/block/` (disks), `/sys/class/power_supply/`, `/sys/devices/`, `/sys/fs/cgroup/` |
| Type | **virtual**, not stored on disk |
| Administration | reading is safe; some files are writable and affect the hardware (e.g. screen brightness, bringing an interface up), so write only when you understand it |

### `/tmp`
| | |
|--|--|
| Purpose | **temporary files** for any program and user |
| Contents | a session's temporary files, pieces of an extracted archive, sockets |
| Examples | `/tmp/deploy-docker-app.lock` (the lock of our `deploy.sh`) |
| Type | **temporary**; on many distributions `tmpfs`, elsewhere on disk and cleaned at boot or periodically |
| Administration | permissions `drwxrwxrwt` (**sticky bit**, `t`): everyone can write, but nobody can delete someone else's file. On our Ubuntu VM `/tmp` is a `tmpfs` (`3.6G`, visible in `df -h`). **The difference from `/var/tmp`:** `/tmp` may be wiped on reboot, files in `/var/tmp` must survive a reboot |

### `/usr`
| | |
|--|--|
| Purpose | the main place for **programs, libraries and shared data**: most of the operational part of the system (Unix System Resources) |
| Contents | mostly **read-only** data that can be shared over a network: programs, libraries, documentation |
| Examples | `/usr/bin/`, `/usr/sbin/`, `/usr/lib/`, `/usr/include/`, `/usr/share/`, `/usr/local/` |
| Type | persistent; the **biggest** directory (3.0G on our VM, Task 21) |
| Administration | **`/usr` is not "user data".** Historically the name comes from "user", but today it holds the system's programs, which `apt` manages. Personal files are in `/home`. By hand we write only into `/usr/local` |

The main subdirectories:

| Subdirectory | Contents | Note |
|--------------|----------|----------|
| `/usr/bin` | the main commands (after usr-merge `/bin` is here too) | `ls`, `git`, `python3`, `curl` |
| `/usr/sbin` | administrative commands | `ufw`, `nginx`, `sshd` |
| `/usr/include` | C/C++ header files | for compiling programs |
| `/usr/lib` | libraries and programs' internal binaries | on Debian/Ubuntu `/usr/lib/x86_64-linux-gnu/` (multiarch), `/usr/lib/systemd/` |
| `/usr/share` | architecture-independent data | documentation, `man` pages, localisation, `/usr/share/zoneinfo/` (time zones: our `Asia/Tbilisi`) |
| `/usr/local` | programs installed **by hand by the administrator** (`/usr/local/bin`, `lib`, `share`) | the package manager **does not touch** it, so an upgrade does not overwrite it. In `PATH` it usually comes before `/usr/bin` |

### `/var`
| | |
|--|--|
| Purpose | **variable data**: whatever grows and changes while the system runs |
| Contents | logs, databases, cache, queues, program state |
| Type | mostly persistent (some subdirectories are temporary or regenerable) |
| Administration | the disk often fills up here (`/var/log`, `/var/lib/docker`), so it is the first place to look when diagnosing a disk problem (Task 21); often a separate partition |

The main subdirectories (with the sizes on our VM, Task 21):

| Subdirectory | Purpose | Examples | Size on our VM |
|--------------|-------------|------------|-------------------|
| `/var/log` | the **logs** of the system and services | `syslog`, `auth.log`, `nginx/access.log`, `journal/` | 46M |
| `/var/lib` | the programs' **state**, which must survive a reboot | `docker`, `containerd`, `postgresql`, `dpkg`, `apt/lists`, `tailscale` | 1.1G |
| `/var/cache` | **regenerable cache**: safe to delete | `apt/archives` (`apt clean`) | 216M |
| `/var/spool` | **queues**: data waiting to be sent or scheduled | `cron/crontabs/` (our cron!), `mail`, `cups` | - |
| `/var/tmp` | temporary files that **survive a reboot** | large temporary data | 52K |
| `/var/backups` | copies of `dpkg`'s status (Debian) | `dpkg.status.*` | 1.2M |
| `/var/www` | the default place for web files on **Debian/Ubuntu** (not in the FHS) | `/var/www/html`, our `/var/www/mgawm` | 408K |

!!! note "`/var/run` and `/var/lock`"
    These two are symbolic links (`/var/run -> /run`, `/var/lock -> /run/lock`) for compatibility. New files are written into `/run`.

## 4. Important configuration files

!!! warning "Reading is safe, change with care"
    Only **read-only** commands are shown below. These files are rarely changed by hand, and **a mistake can lock you out of the server** or stop it from booting. Keep the old version and check the syntax before and after a change.

| File | Purpose | What a mistake breaks |
|-------|-------------|-------------------|
| `/etc/passwd` | the list of users | a mistake can keep you from logging in or break a user |
| `/etc/shadow` | password hashes | password login |
| `/etc/group` | groups and membership | `sudo` rights |
| `/etc/fstab` | what to mount where at boot | **the boot may stop** (emergency mode) |
| `/etc/hosts` | name ↔ IP, locally | name resolution |
| `/etc/hostname` | the system's name | the name can change; it shows in logs and on the network |
| `/etc/resolv.conf` | which DNS resolver to use | names are not resolved |
| `/etc/ssh/sshd_config` | the SSH server configuration | **losing SSH access** |

### `/etc/passwd`
One account per line, fields separated by `:`: `name:x:UID:GID:comment:home:shell`. The `x` means that the password hash is in `/etc/shadow`. The file is **readable by everyone** (`644`), because programs need to translate UID→name. <br>
```bash
cut -d: -f1,3,7 /etc/passwd | tail -n 4
getent passwd k
```
```text
postgres:104:/bin/bash
k:1000:/bin/bash
developer:1001:/bin/bash
deploy:1002:/bin/bash
```
(From our VM, Task 23.) `getent` is better than reading the file directly, because it also takes LDAP and other sources into account. Instead of editing by hand, use `useradd`, `usermod`, `userdel`.

### `/etc/shadow`
Contains the password **hashes** and the password expiry settings. The permissions are restricted (`640 root:shadow`): <br>
```bash
ls -l /etc/shadow
```
```text
-rw-r----- 1 root shadow 1287 ... /etc/shadow
```
Do not show the contents and do not share them. Passwords are changed with `passwd`, not by editing the file. A `!` or `*` in the field means that password login is locked (our `root`: `passwd -S root` → `L`).

### `/etc/group`
Groups and members: `name:x:GID:members`. <br>
```bash
getent group sudo
```
```text
sudo:x:27:k
```
(After Task 23 we removed `developer`.) Adding to a group: `usermod -aG` or `gpasswd`; **without `-a`, `usermod -G` removes you from the other groups.**

### `/etc/fstab`
Which file system to mount where at boot. The fields: `device` (`UUID=` is better), `mount point`, `type`, `options`, `dump`, `pass`. <br>
```bash
cat /etc/fstab
findmnt --verify
```
`findmnt --verify` checks the entries after editing. A faulty line can stop the boot, so a non-critical disk should have the `nofail` option. After a change, `sudo mount -a` tests it without a reboot.

### `/etc/hosts` and `/etc/hostname`
`/etc/hosts` maps local names to IPs (it is checked before DNS): on the host we added `192.168.56.10 app.test` to it (Task 16). `/etc/hostname` is a single line. <br>
```bash
cat /etc/hosts
cat /etc/hostname
hostnamectl
```
The name is changed with `hostnamectl set-hostname`.

### `/etc/resolv.conf`
Which DNS resolver to use. On modern Ubuntu it is a **symbolic link** to a file of `systemd-resolved`, which points to the local resolver (`127.0.0.53`), so manual edits get overwritten: <br>
```bash
readlink -f /etc/resolv.conf
resolvectl status | head -n 12
```
```text
/run/systemd/resolve/stub-resolv.conf
```
(`readlink` was checked on the host. On our VM `resolvectl status` showed `Current DNS Server: 10.0.2.3`, Task 22.) To change DNS use `netplan` or `resolvectl`, not the file.

### `/etc/ssh/sshd_config`
The SSH server configuration. The file contains the line `Include /etc/ssh/sshd_config.d/*.conf` (confirmed on the host), so additional files (`10-hardening.conf`) are separate and upgrades do not overwrite them. **In `sshd` the first value of each parameter wins**, so because of the `Include` the files in `sshd_config.d` take precedence. <br>
```bash
sudo sshd -t                  # syntax check, changes nothing
sudo sshd -T | head -n 12     # the parameters actually in effect
```
Restarting SSH with a faulty configuration **locks you out of the server**. So first `sshd -t`, keep the current session open, and only then restart (Task 23).

## 5. Virtual file systems

A file system does not always mean a disk. A **virtual** file system is information that the kernel exposes in the form of files: it is not stored on disk, the files often have size 0, and the contents are generated **when they are read**.

| | procfs | sysfs | devtmpfs | tmpfs |
|--|--------|-------|----------|-------|
| Mount point | `/proc` | `/sys` | `/dev` | `/tmp`, `/run`, `/dev/shm` (depends on the distribution) |
| What it shows | processes and kernel statistics | devices, drivers, kernel objects | device files | **real files**, in RAM (and swap) |
| Who fills it | the kernel | the kernel | the kernel and `udev` | any program |
| On reboot | rebuilt | rebuilt | rebuilt | **the contents are lost** |
| Size | 0 | 0 | small | limited (by default ~50% of RAM) |

**The difference from physical storage:** a physical file system (ext4, XFS) has blocks on a disk, and the data stays there without power. A virtual one does not exist in a stopped system, and `tmpfs` is fast but temporary. They do not take up disk space (on our VM the `tmpfs` sizes show in `df`, but that is a RAM limit, not disk usage).

### procfs (`/proc`)
```bash
cat /proc/loadavg
head -n 3 /proc/meminfo
ls /proc/self | head
```
```text
1.54 1.35 1.05 1/1499 15512
MemTotal:       32761252 kB
MemFree:        22087568 kB
MemAvailable:   25489020 kB
```
(From the host.) `uptime` and `free` read these files: the `available` column of `free -h` comes from `MemAvailable` in `/proc/meminfo` (Task 20). The first three numbers of `/proc/loadavg` are exactly the load average of `uptime`.

### sysfs (`/sys`)
```bash
ls /sys/class/net
cat /sys/class/net/lo/operstate
ls /sys/block
```
`/sys/class/net/` lists the network interfaces (on our VM `enp0s3`, `enp0s8`, `tailscale0`, `lo` and the Docker bridges), `/sys/block/` the disks. One file = one value.

### devtmpfs (`/dev`)
```bash
ls -l /dev/null /dev/zero /dev/random /dev/tty
```
```text
crw-rw-rw- 1 root root 1, 3 ... /dev/null
crw-rw-rw- 1 root root 1, 8 ... /dev/random
crw-rw-rw- 1 root tty  5, 0 ... /dev/tty
crw-rw-rw- 1 root root 1, 5 ... /dev/zero
```
A `c` as the first character means a **character** device (`b` = block, i.e. disks); `1, 3` are the kernel's device numbers (major, minor). `> /dev/null` in commands throws the output away (e.g. `yes > /dev/null` in Task 20).

### tmpfs
```bash
df -h -t tmpfs
findmnt -t tmpfs
```
```text
Filesystem      Size  Used Avail Use% Mounted on
tmpfs           1.5G  1.4M  1.5G   1% /run
tmpfs           3.6G  1.1M  3.6G   1% /dev/shm
tmpfs           3.6G     0  3.6G   0% /tmp
tmpfs           729M  8.0K  729M   1% /run/user/1000
```
(From our VM, Task 21.) With `7.1 GiB` of RAM, `/tmp` and `/dev/shm` are each ~50% (3.6G), `/run` ~20% (1.5G). This is the maximum, not the space in use: memory is used only for the size of the actual files.

## 6. Practical commands

| Command | What it does |
|----------|-------------|
| `ls -la /` | the contents of the root with permissions, ownership and symbolic links |
| `tree -L 2 /` | as a tree, 2 levels deep (`sudo apt install tree`) |
| `findmnt` | the tree of all mounts: what is mounted where, with which file system |
| `df -h` | space usage on the file systems |
| `du -sh /var/log` | the total size of a particular directory |
| `pwd` | the current directory (full path) |
| `stat /` | details: size, permissions, owner, times, inode |
| `file /bin/ls` | the file type (`file -L` follows the link) |
| `readlink -f /bin` | the final target of a symbolic link |
| `mount` | the list of mounted file systems (`findmnt` is more readable) |

```bash
ls -la /
```
```text
lrwxrwxrwx   1 root root          7 ... bin -> usr/bin
drwxr-xr-x   4 root root       4096 ... boot
drwxr-xr-x  22 root root       4920 ... dev
drwxr-xr-x 159 root root      12288 ... etc
drwxr-xr-x   3 root root       4096 ... home
lrwxrwxrwx   1 root root          7 ... lib -> usr/lib
lrwxrwxrwx   1 root root          9 ... lib64 -> usr/lib64
drwx------   2 root root      16384 ... lost+found
dr-xr-xr-x 355 root root          0 ... proc
drwx------   8 root root       4096 ... root
drwxr-xr-x  40 root root       1120 ... run
lrwxrwxrwx   1 root root          8 ... sbin -> usr/sbin
dr-xr-xr-x  13 root root          0 ... sys
drwxrwxrwt  26 root root     110592 ... tmp
drwxr-xr-x  13 root root       4096 ... usr
drwxr-xr-x  11 root root       4096 ... var
```
(From the host, shortened.) **How to read it:** the first character is the type (`d` directory, `l` symbolic link, `-` ordinary file); the next nine are the permissions; `proc` and `sys` have size `0` (virtual); `/root` is `drwx------` (root only); `/tmp` is `drwxrwxrwt` (sticky bit); `bin -> usr/bin` is the usr-merge. <br>

```bash
df -h /
du -sh /var/log
readlink -f /bin
file -L /bin/ls
```
```text
Filesystem                         Size  Used Avail Use% Mounted on
/dev/mapper/ubuntu--vg-ubuntu--lv   12G  4.1G  6.6G  39% /

46M     /var/log

/usr/bin

/bin/ls: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, ...
```
(`df` and `du` from our VM; `readlink`, `file` from the host.) <br>

```bash
findmnt -t proc,sysfs,devtmpfs -o TARGET,SOURCE,FSTYPE
```
```text
TARGET     SOURCE FSTYPE
/sys       sysfs  sysfs
/proc      proc   proc
/dev       udev   devtmpfs
```
(From the host.) With `findmnt` you choose the columns yourself (`-o`) and filter by type (`-t`); this is handier than `mount`.

## 7. Directory categories and types

### By function

| Category | Directories | What they have in common |
|-----------|--------------|-----------------|
| **System binaries** | `/bin`, `/sbin`, `/usr/bin`, `/usr/sbin` | executable programs, owned by the package manager |
| **Configuration** | `/etc`, `/etc/opt` | text, machine-specific rules |
| **User data** | `/home`, `/root` | people's files: **the most valuable for backups** |
| **Shared libraries** | `/lib`, `/lib64`, `/usr/lib`, `/usr/lib64` | `.so` files that programs share |
| **Virtual file systems** | `/proc`, `/sys`, `/dev` (+ `/dev/shm`, `/dev/pts`) | a view of the kernel, not on disk |
| **Runtime data** | `/run`, `/var/run` -> `/run`, `/var/lock` -> `/run/lock` | since boot; `tmpfs`; lost on reboot |
| **Temporary data** | `/tmp`, `/var/tmp`, `/var/cache` | `/tmp` may be wiped on reboot, `/var/tmp` not, `/var/cache` is regenerated |
| **Application data** | `/var/lib`, `/srv`, `/opt`, `/usr/local`, `/var/www` | program state and data (databases, containers, sites) |
| **System logs** | `/var/log` (+ `journalctl`) | variable, growing, cleaned by `logrotate` |

**The main differences:** `etc` is static (changed by hand), `var` is dynamic (programs write to it), `usr` is mostly read-only, `run`/`tmp` are temporary, `proc`/`sys`/`dev` do not exist on disk. This difference decides **what we need in a backup** (`/etc`, `/home`, the programs' data in `/var/lib`) and **what can safely be thrown away** (`/var/cache`, `/tmp`).

### 7.1 Directory types according to the FHS
The FHS classifies directories by two independent properties, and every directory sits at the intersection of these two axes:

| Property | Two values | What it means |
|--------|-----------------|-------------|
| **Shareability** | **shareable** / **unshareable** | whether the files can be used by several computers at once (e.g. over NFS). Unshareable files belong to one specific machine |
| **Variability** | **static** / **variable** | **static**: does not change without the administrator's intervention (programs, libraries, documentation). **variable**: programs write to it themselves and it changes |

| | **static** (does not change by itself) | **variable** (changes while running) |
|--|--------------------------------|----------------------------------|
| **shareable** | `/usr`, `/opt` | `/var/mail`, `/var/spool/news` |
| **unshareable** | `/etc`, `/boot` | `/var/run` (now `/run`), `/var/lock` |

(These are the examples the FHS itself gives. Not every directory appears in this table. The virtual `/proc`, `/sys`, `/dev` fall outside this scheme because they do not exist on disk, and where `/home` belongs depends on the policy of the particular system.)

**Why this matters in practice:**

| Type | Practical consequence |
|------|-------------------|
| **static** | can be mounted read-only: such a rule on `/usr` protects against malicious or accidental changes. It is also easy to restore, since it can be reinstalled with `apt` |
| **variable** | changes intensively, so it needs frequent backups, and its disk growth is monitored (`/var/log`, `/var/lib`) |
| **shareable** | one `/usr` or `/opt` can be shared with many machines over the network to save disk space |
| **unshareable** | each machine has its own configuration (`/etc`) and state, so they cannot be shared |

**Examples from our VM:** `/usr` (3.0G) is static + shareable: it can be restored with `apt`, and we leave it out of the backup. `/etc` is unshareable + static: the configuration we wrote by hand is exactly what must go into the backup (Task 24). `/var/lib` is variable + unshareable: databases and Docker. Copying a running database's files directly does not give a clean copy (the files keep changing meanwhile), which is why we use `pg_dumpall`.

### 7.2 File types
In Linux **everything is a file**, but files come in different **types**. The type is shown by the first character of `ls -l` (or read in words with `stat -c %F`):

| Character | Type | What it is | Example | `stat` result |
|---------|------|---------|----------|-------------------|
| `-` | regular file | text, binary, data | `/etc/passwd` | `regular file` |
| `d` | directory | a list of other files | `/usr` | `directory` |
| `l` | symbolic link | a pointer to another path | `/bin -> usr/bin` | `symbolic link` |
| `c` | character device | a byte stream of data (terminals, `/dev/null`) | `/dev/null` | `character special file` |
| `b` | block device | data in blocks (disks) | `/dev/sda` | `block special file` |
| `s` | socket | communication between processes | `/run/docker.sock` | `socket` |
| `p` | named pipe (FIFO) | one process's output as another's input | `mkfifo` | `fifo` |

```bash
stat -c '%F | %n' /etc/passwd /usr /bin /dev/null /dev/sda /run/docker.sock
```
```text
regular file | /etc/passwd
directory | /usr
symbolic link | /bin
character special file | /dev/null
block special file | /dev/sda
socket | /run/docker.sock
```
(From the host.) The corresponding `ls -l`: <br>
```text
-rw-r--r--  1 root root   2868 ... /etc/passwd
drwxr-xr-x 13 root root   4096 ... /usr
lrwxrwxrwx  1 root root      7 ... /bin -> usr/bin
crw-rw-rw-  1 root root   1, 3 ... /dev/null
brw-rw----  1 root disk   8, 0 ... /dev/sda
srw-rw----  1 root docker    0 ... /run/docker.sock
```
For `/dev/null` and `/dev/sda` there are two numbers in place of the size (`1, 3` and `8, 0`): these are the device's **major/minor numbers**, not bytes. `/run/docker.sock` is a socket, so the `docker` command talks to the daemon through this file, and its group `docker` means that only members of that group can control Docker. <br>

**Useful searches by type:** <br>
```bash
find /run -maxdepth 2 -type s    # sockets
find /etc -maxdepth 1 -type l    # symbolic links
find /dev -maxdepth 1 -type b    # disks (block)
```
The `find -type` letters are the same: `f` ordinary file, `d` directory, `l` link, `s` socket, `b`/`c` devices, `p` pipe. This continues Task 21's `find -mtime` command; now we filter by type.

## 8. Architecture diagrams

### 8.1 The main structure
`/` and its main branches in five groups. The **virtual** file systems (`/proc`, `/sys`, `/dev`, `/run`) have a red border, the **temporary** one (`/tmp`) a thick orange border, the **symbolic links** a dashed border (usr-merge).

```mermaid
flowchart LR
    ROOT(["/"])
    ROOT --> G1
    ROOT --> G6
    ROOT --> G2
    ROOT --> G3
    ROOT --> G4
    ROOT --> G5

    subgraph G1["Programs"]
        USR["/usr"]
        OPT["/opt"]
    end
    subgraph G6["usr-merge links"]
        BIN["/bin"]
        SBIN["/sbin"]
        LIB["/lib"]
        LIB64["/lib64"]
    end
    subgraph G2["Configuration"]
        ETC["/etc"]
        BOOT["/boot"]
    end
    subgraph G3["Data"]
        HOME["/home"]
        ROOTH["/root"]
        VAR["/var"]
        SRV["/srv"]
    end
    subgraph G4["Virtual"]
        PROC["/proc"]
        SYS["/sys"]
        DEV["/dev"]
        RUN["/run"]
    end
    subgraph G5["Temporary"]
        TMP["/tmp"]
        MEDIA["/media"]
        MNT["/mnt"]
    end

    classDef virt stroke:#e91e63,stroke-width:3px
    classDef temp stroke:#ff9800,stroke-width:3px
    classDef link stroke-dasharray: 5 5
    class PROC,SYS,DEV,RUN virt
    class TMP temp
    class BIN,SBIN,LIB,LIB64 link
```

### 8.2 `/usr` and `/var` in detail
```mermaid
flowchart LR
    U["/usr"] --> UB["bin"]
    U --> US["sbin"]
    U --> UI["include"]
    U --> UL["lib"]
    U --> ULO["local"]
    U --> USH["share"]
    ULO --> ULB["bin, lib, share<br>installed by hand"]
    USH --> USD["man, doc, zoneinfo<br>locale"]
    UL --> ULD["x86_64-linux-gnu<br>systemd"]

    V["/var"] --> VC["cache"]
    V --> VL["lib"]
    V --> VLG["log"]
    V --> VS["spool"]
    V --> VT["tmp"]
    V -.->|"link"| VR["run -> /run"]
    VL --> VLD["docker, postgresql<br>dpkg, apt"]
    VS --> VSD["cron, mail"]
```

### 8.3 Where does it belong, and why
```mermaid
flowchart LR
    Q{"What type<br>of file is it?"}
    Q -->|"configuration"| A["/etc"]
    Q -->|"program or library"| B["/usr<br>by hand: /usr/local or /opt"]
    Q -->|"log"| C["/var/log"]
    Q -->|"program state<br>database, container"| D["/var/lib"]
    Q -->|"running process's<br>PID, socket"| E["/run"]
    Q -->|"temporary"| F["/tmp lost on reboot<br>/var/tmp stays"]
    Q -->|"user's file"| G["/home"]
```

## 9. Practical scenarios

| What I need | Where I look | Command |
|-------------|-----------|----------|
| **System logs** (SSH, sudo, services) | `/var/log/`, `journalctl` | `journalctl -u ssh -n 20`, `sudo tail -f /var/log/auth.log`, `ls -la /var/log` (Task 13) |
| **Nginx logs** | `/var/log/nginx/access.log`, `error.log` | `sudo tail -n 20 /var/log/nginx/error.log` |
| **Application configuration** | `/etc/<service>/` (system), `~/.config/` (user) | `ls /etc/nginx/`, `sudo nginx -T` (the effective config from all files) |
| **User directories** | `/home/<name>`, root: `/root` | `getent passwd k` (the sixth field = home), `echo ~` |
| **Runtime information** | `/run`, `/proc` | `ls /run`, `cat /proc/loadavg`, `ls /proc/$$` (the current shell's process) |
| **Persistent application state** | `/var/lib/<service>/` | `sudo du -sh /var/lib/*`: Docker, Postgres, `dpkg` (Task 21) |
| **Finding out about removable disks and mounts** | `findmnt`, `/proc/mounts` | `findmnt`, `lsblk`, `df -h` |
| **Checking a symbolic link** | - | `ls -l /bin`, `readlink -f /var/run`, `namei -l /var/run` |
| **cron jobs** | `/var/spool/cron/crontabs/<user>` (Debian/Ubuntu), `/etc/cron.d/` | `crontab -l` (we do not edit the file directly) |
| **The disk is filling up: what is taking the space** | `/var/log`, `/var/lib/docker`, `/home` | <code>sudo du -xh / --max-depth=1 &#124; sort -rh &#124; head</code> (Task 21) |
| **What to put in the backup** | `/etc`, `/home`, `/var/lib` (databases), `/var/www`, your own scripts | see Task 24 |

**Example: "the site does not open".** (1) Configuration: `/etc/nginx/sites-enabled/` (only links: `ls -l` shows which `sites-available` file each one points to). (2) Log: `/var/log/nginx/error.log`. (3) Is the port listening: `ss -tlnp` (based on information from `/proc`). (4) Files: `/var/www/mgawm`. (5) Has the disk filled up: `df -h /`. These five directories follow the same FHS logic.

## Summary
- **One tree, rooted at `/`**: disks are attached into it (`mount`), so you think only about paths, not disks.
- **The FHS is a recommendation**: it is typical, but there are differences between distributions (usr-merge, `lib32`, `/swap.img`, NixOS).
- **Configuration** in `/etc`, **variable data** in `/var`, **programs** in `/usr`, **personal files** in `/home`.
- **FHS types:** static/variable and shareable/unshareable (`/usr` static, `/etc` unshareable, `/var` variable); **file types:** `-`, `d`, `l`, `c`, `b`, `s`, `p`.
- **Virtual** ones (`/proc`, `/sys`, `/dev`) are not on disk, **temporary** ones (`/run`, `/tmp`) do not survive a reboot.
- `/var/run` -> `/run`, `/bin` -> `/usr/bin`: symbolic links for compatibility.
