# Task 25 — Performance Optimization



## 1. Expose the "resource eaters"
Before you turn anything off, see which services load when the system starts and how much time each one takes:

```bash
# see how long each service takes to start
systemd-analyze blame
```
If you see services you do not need (for example apache2 when you use only nginx, or snapd), you can turn them off.

## 2. Disabling unneeded services (systemd)
If you found a service you do not need, use disable (so that it no longer starts at boot) and stop (so that it stops right now):

For example, if you have bluetooth on the server (which you do not need):
```bash
sudo systemctl stop bluetooth
```

```bash
sudo systemctl disable bluetooth
```

If you do not use Snap packages (Snap often slows the system down):
```bash
sudo systemctl stop snapd
```
```bash
sudo systemctl disable snapd
```

## 3. Optimising memory (RAM): "swappiness"
Linux uses swap (the hard disk) when the RAM fills up. By default Ubuntu starts using swap early, which slows the system down. Check the current value:

```bash
cat /proc/sys/vm/swappiness
```
If it is 60, change it to 10 (which means swap will be used only in extreme cases):

```bash
sudo sysctl vm.swappiness=10
```
(To keep it after a reboot, write it into the /etc/sysctl.conf file.)

## 4. Optimising PostgreSQL (since you have it installed)
The default PostgreSQL configuration is designed for very weak machines. You can speed it up in the file /etc/postgresql/XX/main/postgresql.conf

Change these parameters (according to your RAM):

- `shared_buffers`: give it about 25% of the RAM (e.g. if you have 2GB, set 512MB).
- `effective_cache_size`: give it 50-75% of the RAM.
- `work_mem`: raise it from 4MB to 16MB (for complex queries).

## 5. Network optimisation (limits)
Raise the maximum number of open files, so that the server can handle more connections: open /etc/security/limits.conf and add at the end:

```text
* soft nofile 65535
* hard nofile 65535
```

## Checking the result
After the optimisation run htop or glances (which we installed in the earlier tasks) and see:

- **Tasks:** did the number of running processes go down?
- **Load Average:** did the load drop?
- **RAM:** how much less memory is used in the "IDLE" (resting) state?

```console
k@devserver:~$ systemd-analyze blame
5.514s motd-news.service
4.413s dev-mapper-ubuntu\x2d\x2dvg\x2dubuntu\x2d\x2dlv.device
3.754s docker.service
2.625s postgresql@16-main.service
2.132s snapd.service
1.774s grub-common.service
1.640s man-db.service
1.440s dev-hugepages.mount
1.434s dev-mqueue.mount
1.425s sys-kernel-debug.mount
1.384s sys-kernel-tracing.mount
1.291s keyboard-setup.service
1.230s kmod-static-nodes.service
1.213s lvm2-monitor.service
1.179s apparmor.service
1.129s modprobe@configfs.service
1.075s upower.service
1.042s modprobe@dm_mod.service
1.000s systemd-udev-trigger.service
 959ms modprobe@drm.service
 901ms apport.service
 899ms modprobe@efi_pstore.service
 872ms modprobe@fuse.service
 867ms apt-daily-upgrade.service
 855ms apt-daily.service
 850ms modprobe@loop.service
 840ms systemd-logind.service
 814ms e2scrub_reap.service
 769ms dbus.service
 711ms dpkg-db-backup.service
 663ms user@1000.service
 630ms fwupd.service
 628ms systemd-modules-load.service
 578ms systemd-remount-fs.service
lines 1-34


k@devserver:~$ sudo systemctl stop snapd
Stopping 'snapd.service', but its triggering units are still active:
snapd.socket
k@devserver:~$ sudo systemctl disable snapd
Removed "/etc/systemd/system/multi-user.target.wants/snapd.service".
Disabling 'snapd.service', but its triggering units are still active:
snapd.socket
k@devserver:~$ cat /proc/sys/vm/swappiness
60
k@devserver:~$ sudo sysctl vm.swappiness=10
vm.swappiness = 10
k@devserver:~$ sudo nano /etc/sysctl.conf

```

Applying the change right now:

```console
k@devserver:~$ sudo sysctl -p
vm.swappiness = 10
```


## Optimising the database

### 1. Your PostgreSQL version
Run this command to find out the exact path:

```bash
ls /etc/postgresql/
```
If it printed, for example, 14, then the path will be /etc/postgresql/14/main/postgresql.conf.

### 2. Finding and changing the parameters
PostgreSQL's configuration file is very large (hundreds of lines). Instead of searching line by line, use Nano's search function:

1. Open the file (put your version in place of XX):
   ```bash
   sudo nano /etc/postgresql/XX/main/postgresql.conf
   ```
2. Press Ctrl + W (Where is) – this opens the search.
3. Type the word (for example: shared_buffers) and press Enter.
4. Delete the old value and write the new one. Important: if there is a # character at the start of the line, delete it too (this means the parameter becomes active).

Set these values (if you have 2GB of RAM):

- `shared_buffers = 512MB`
- `effective_cache_size = 1536MB` (this is 75% of 2GB)
- `work_mem = 16MB`

### 3. Saving and restarting
Once you have changed all three parameters:

- Ctrl + O, then Enter (save).
- Ctrl + X (exit).

For the changes to take effect, you must restart the Postgres service:

```bash
sudo systemctl restart postgresql
```

### 4. How do we check that Postgres "saw" the change?
You can ask the system directly from the database:

```bash
sudo -u postgres psql -c "SHOW shared_buffers;"
```
If it printed 512MB, the optimisation succeeded!

```console
k@devserver:~$ ls /etc/postgresql/
16
k@devserver:~$ sudo nano /etc/postgresql/16/main/postgresql.conf
k@devserver:~$ sudo systemctl restart postgresql
k@devserver:~$ sudo -u postgres psql -c "SHOW shared_buffers;"
 shared_buffers
----------------
 512MB
(1 row)

k@devserver:~$
```


## Optimising the system

```bash
sudo nano /etc/security/limits.conf
```

What to do inside:

1. Go to the end of the file (with the arrow keys).
2. On the last line (where it says `# End of file`), just above or below it, add these two lines:
   ```text
   * soft nofile 65535
   * hard nofile 65535
   ```
3. Save: Ctrl + O, then Enter.
4. Exit: Ctrl + X.

### Why do we do this? (part of the optimisation)
By default Linux has a limit on how many files (or network connections) one user can work with at the same time (usually 1024).

If your PostgreSQL or Nginx receives many requests, this limit may not be enough, and the system may slow down or throw errors. With this change we give the server "room to breathe".

### How do you check the result?
To see whether the limit changed, you have to log out of the session and log in again (or reboot the server), and then type:

```bash
ulimit -n
```
If it shows 65535, everything is perfect!


Since you have already written 65535 into limits.conf, for the change to take effect you need to:

- log out of the session (exit) and log in again over SSH.
- if it still shows 1024, reboot the server:

```bash
sudo reboot
```
After the reboot run `ulimit -n` again, and you should get 65535.

### Why is this important for optimisation?
Imagine that your PostgreSQL database is handling many connections at once, while Nginx is serving files and Netdata is monitoring. Each of these actions is an "open file". If the limit is 1024, the server simply says "I cannot accept more connections", and the application stops.

### ✅ Summary (Task 25 is done):

- **Services:** turned off the unneeded ones (`systemctl disable`).
- **Swappiness:** set to 10 (efficient use of RAM).
- **Postgres:** increased `shared_buffers` and `work_mem`.
- **Limits:** raised `nofile` to 65535.

With this your Ubuntu Server is now much "snappier" and ready for real loads.



```console
k@devserver:~$ ulimit -n
65535
```




Checking the resources in htop: CPU

```console

 1791 netdata     20   0 99804  9304  5616 R   7.6  0.1  0:14.74 /usr/libexec/netdata/plugins.d/apps.plugin 1
   2969 k           20   0  7340  3700  3440 S   0.8  0.0  0:03.00 bash -c while true; do sleep 1;head -v -n 8 /proc/meminfo; head -v -n 2 /proc/stat /proc/version /proc/uptime /proc/loadavg /proc/sys/fs/fi
   4600 k           20   0  9740  6252  4200 R   8.0  0.1  0:01.89 htop
   1065 root        20   0 1969M 59984 35380 S   2.9  0.7  0:08.14 /usr/bin/containerd
   1157 root        20   0 2373M 99.6M 64344 R   4.6  1.3  0:11.32 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1747 netdata     20   0  725M 95336 26324 S   2.1  1.2  0:04.88 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1781 netdata     20   0  4588  3444  2948 S   0.0  0.0  0:01.71 bash /usr/libexec/netdata/plugins.d/tc-qos-helper.sh 1
   1887 netdata     20   0 1322M  107M 67444 S   2.5  1.4  0:06.19 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   1980 root        20   0 1204M 11460  7396 S   0.8  0.1  0:00.88 /usr/bin/containerd-shim-runc-v2 -namespace moby -id 31a8450ff79eb204df0c80f8fe4af0bcc11dd55c0ee4804e4c663a4c30119234 -address /run/contain
   2134 netdata     20   0 1322M  107M 67444 S   1.3  1.4  0:01.16 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   2332 netdata     20   0 1322M  107M 67444 S   0.4  1.4  0:01.26 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   1067 root        20   0 1969M 59984 35380 S   1.7  0.7  0:04.35 /usr/bin/containerd
   1154 root        20   0  466M 35776 16940 R   0.8  0.4  0:01.60 /usr/bin/python3 /usr/bin/fail2ban-server -xf start
   1362 root        20   0 2373M 99.6M 64344 S   1.3  1.3  0:03.20 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1658 netdata     20   0  725M 95336 26324 S   0.0  1.2  0:01.04 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1754 netdata     20   0  725M 95336 26324 S   0.8  1.2  0:01.20 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1764 netdata     20   0  725M 95336 26324 S   2.1  1.2  0:03.08 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1768 netdata     20   0  725M 95336 26324 S   0.4  1.2  0:07.01 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1979 root        20   0 1204M 11460  7396 S   0.8  0.1  0:01.54 /usr/bin/containerd-shim-runc-v2 -namespace moby -id 31a8450ff79eb204df0c80f8fe4af0bcc11dd55c0ee4804e4c663a4c30119234 -address /run/contain
   2306 netdata     20   0 1322M  107M 67444 S   0.0  1.4  0:01.84 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   2315 root        20   0 2373M 99.6M 64344 S   1.3  1.3  0:03.30 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   2966 k           20   0 15284  8100  5896 S   0.8  0.1  0:03.87 sshd: k@pts/0
    902 messagebus  20   0  9888  5632  4592 R   2.5  0.1  0:03.83 @dbus-daemon --system --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
    927 root        20   0 18168  8840  7756 S   1.3  0.1  0:01.51 /usr/lib/systemd/systemd-logind
   1144 root        20   0 1969M 59984 35380 S   2.5  0.7  0:01.30 /usr/bin/containerd
   1160 root        20   0 2373M 99.6M 64344 S   2.1  1.3  0:02.60 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1630 netdata     20   0  725M 95336 26324 S   0.8  1.2  0:00.81 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1732 netdata     20   0  725M 95336 26324 S   0.8  1.2  0:01.76 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1736 netdata     20   0  725M 95336 26324 S   0.4  1.2  0:00.37 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1739 netdata     20   0  725M 95336 26324 S   0.0  1.2  0:00.25 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1753 netdata     20   0  725M 95336 26324 S   0.4  1.2  0:00.22 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1755 netdata     20   0  725M 95336 26324 S   0.4  1.2  0:00.36 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1770 netdata     20   0  725M 95336 26324 S   0.0  1.2  0:00.30 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1776 netdata     20   0 87984  6076  5100 S   0.0  0.1  0:00.36 /usr/libexec/netdata/plugins.d/debugfs.plugin 1
   1782 root        20   0 14124  5236  4456 S   0.0  0.1  0:00.29 /usr/libexec/netdata/plugins.d/nfacct.plugin 1
   1797 netdata     20   0  126M  5796  4888 S   0.0  0.1  0:00.34 /usr/libexec/netdata/plugins.d/network-viewer.plugin 1
   1866 netdata     20   0 87984  6076  5100 S   0.4  0.1  0:00.69 /usr/libexec/netdata/plugins.d/debugfs.plugin 1
   1888 netdata     20   0 1322M  107M 67444 S   0.8  1.4  0:01.55 /usr/libexec/netdata/plugins.d/go.d.plugin 1
```

RAM

```console
  1778 netdata     20   0 1322M  107M 67444 S   0.0  1.4  0:02.71 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   1887 netdata     20   0 1322M  107M 67444 S   2.2  1.4  0:07.42 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   1888 netdata     20   0 1322M  107M 67444 S   0.0  1.4  0:01.92 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   1889 netdata     20   0 1322M  107M 67444 S   1.4  1.4  0:02.14 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   1890 netdata     20   0 1322M  107M 67444 S   0.7  1.4  0:02.50 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   2121 netdata     20   0 1322M  107M 67444 S   0.0  1.4  0:01.12 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   2134 netdata     20   0 1322M  107M 67444 S   0.0  1.4  0:01.52 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   2152 netdata     20   0 1322M  107M 67444 S   0.0  1.4  0:00.04 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   2305 netdata     20   0 1322M  107M 67444 S   0.0  1.4  0:00.00 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   2306 netdata     20   0 1322M  107M 67444 S   0.7  1.4  0:02.25 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   2307 netdata     20   0 1322M  107M 67444 S   0.0  1.4  0:00.56 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   2332 netdata     20   0 1322M  107M 67444 S   0.0  1.4  0:01.26 /usr/libexec/netdata/plugins.d/go.d.plugin 1
   1149 root        20   0 2373M  100M 64516 S   0.0  1.3  0:02.06 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1157 root        20   0 2373M  100M 64516 S   3.6  1.3  0:12.92 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1158 root        20   0 2373M  100M 64516 S   0.0  1.3  0:00.08 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1159 root        20   0 2373M  100M 64516 S   0.0  1.3  0:01.55 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1160 root        20   0 2373M  100M 64516 S   0.0  1.3  0:02.74 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1161 root        20   0 2373M  100M 64516 S   0.0  1.3  0:00.00 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1207 root        20   0 2373M  100M 64516 S   0.0  1.3  0:00.32 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1233 root        20   0 2373M  100M 64516 S   0.0  1.3  0:00.24 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1301 root        20   0 2373M  100M 64516 S   0.0  1.3  0:00.00 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1320 root        20   0 2373M  100M 64516 S   0.0  1.3  0:00.39 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1362 root        20   0 2373M  100M 64516 S   2.2  1.3  0:03.97 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1384 root        20   0 2373M  100M 64516 S   1.4  1.3  0:04.09 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1924 root        20   0 2373M  100M 64516 S   2.2  1.3  0:04.00 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1935 root        20   0 2373M  100M 64516 S   0.0  1.3  0:03.51 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1936 root        20   0 2373M  100M 64516 S   0.0  1.3  0:00.22 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   2315 root        20   0 2373M  100M 64516 S   0.0  1.3  0:03.88 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock
   1108 netdata     20   0  723M 95264 25952 S   0.0  1.2  0:01.97 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1166 netdata     20   0  723M 95264 25952 S   0.0  1.2  0:00.05 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1602 netdata     20   0  723M 95264 25952 S   0.0  1.2  0:00.00 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1603 netdata     20   0  723M 95264 25952 S   0.0  1.2  0:00.00 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1618 netdata     20   0  723M 95264 25952 S   0.0  1.2  0:00.00 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1627 netdata     20   0  723M 95264 25952 S   0.0  1.2  0:00.18 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1628 netdata     20   0  723M 95264 25952 S   0.0  1.2  0:00.06 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1629 netdata     20   0  723M 95264 25952 S   0.7  1.2  0:00.06 /usr/sbin/netdata -P /run/netdata/netdata.pid -D
   1630 netdata     20   0  723M 95264 25952 S   0.0  1.2  0:00.91 /usr/sbin/netdata -P /run/netdata/netdata.pid -D

```
