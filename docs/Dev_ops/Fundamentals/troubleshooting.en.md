# Troubleshooting reference

Real problems we ran into during the course: symptom, cause and fix. We will need the first entry most often, so it is described in detail.

## ⏰ The VM's clock falls behind: `apt` error "not valid yet"

**This will happen again** when you put the laptop to sleep, or the VirtualBox VM is paused and later resumed. If `apt update` reports a strange error or certificates are "not yet valid", **check the clock first**.

```mermaid
flowchart TD
    A["The laptop is asleep<br>or the VM is paused"] --> B["The VM's clock stops"]
    B --> C["After waking up the clock<br>shows the old time: tens of minutes<br>or hours behind"]
    C --> D["chronyd corrects it slowly<br>(slew), it would take days"]
    C --> E["apt: Release file is not valid yet<br>TLS: certificate not yet valid"]
    E --> F["sudo chronyc makestep<br>the clock is corrected now"]
    F --> G["apt update works"]
    D -.->|"permanent fix"| H["makestep 1 -1<br>/etc/chrony/conf.d/"]
```

### Symptom
```text
$ sudo apt update
Get:2 http://ge.archive.ubuntu.com/ubuntu resolute-updates InRelease [137 kB]
Error: Release file for http://ge.archive.ubuntu.com/ubuntu/dists/resolute-updates/InRelease
       is not valid yet (invalid for another 6min 42s). Updates for this repository will not be applied.
Error: Release file for http://security.ubuntu.com/ubuntu/dists/resolute-security/InRelease
       is not valid yet (invalid for another 6min 12s). ...
```
`apt` rejects a file whose date is **ahead of** the VM's clock: for security reasons it does not trust signatures that come "from the future". As a result the packages are not updated (`apt upgrade` could not get 11 updates).

### Diagnosis
```text
$ timedatectl
               Local time: Mon 2026-11-16 01:18:42 +04
           Universal time: Sun 2026-11-15 21:18:42 UTC
                 RTC time: Sun 2026-11-15 21:12:37
System clock synchronized: no
              NTP service: active

$ chronyc tracking | head -n 6
Reference ID    : B97DBE7A (ntp-nts-2.ps5.canonical.com)
Stratum         : 3
Ref time (UTC)  : Mon Nov 16 07:52:11 2026
System time     : 38032.199218750 seconds slow of NTP time
```
| Line | What it means |
|------|-------------|
| `System clock synchronized: no` | the clock is **not** synchronised with NTP, although `NTP service: active` is on |
| `System time: 38032 seconds slow` | the VM's clock is **~10.5 hours behind** the real time (`Local time` showed 01:18, while it was actually 11:52) |
| `RTC time` | the virtual machine's "hardware" clock was behind too |

!!! warning "\"6 minutes\" ≠ the size of the lag"
    `apt` says the file is "not valid yet (6min 42s)", but that number only measures how far **the mirror's last update time** is ahead of the VM's clock. The real lag was much bigger (38032 seconds). The exact value shows in `chronyc tracking` (`System time`); we do not trust `apt`'s message for it.

### Cause
1. While the laptop sleeps or the VM is paused, the VM's clock **does not run**. On waking up it shows the old time.
2. `chronyd` corrects a big offset by itself only **slowly** (by slightly changing the clock's rate); correcting 10 hours would take days. By default it "jumps" the clock in one step only at startup, during the first three updates (`makestep 1 3`).

### Fix
```bash
sudo chronyc makestep
```
```text
$ sudo chronyc makestep
200 OK
$ date
Mon Nov 16 11:52:46 AM +04 2026
```
The `makestep` command tells `chronyd`: correct the clock **right now**. After that `sudo apt update` works.

### Permanent fix (applied)
```bash
echo "makestep 1 -1" | sudo tee /etc/chrony/conf.d/makestep.conf
sudo systemctl restart chrony
```
`makestep 1 -1` means: if the offset is more than 1 second, **always** correct it immediately (the second number is the limit on such attempts, `-1` = unlimited; the default `3` covers only the first three updates). For a VM that is paused often, this is safe. Checking: <br>
```bash
chronyc tracking | grep -E "System time|Leap"
timedatectl | grep synchronized
```

The real result: <br>
```text
$ cat /etc/chrony/conf.d/makestep.conf
makestep 1 -1
```
After rebooting the VM: `System clock synchronized: yes`. The file is in `conf.d/` and not in `chrony.conf`, so an upgrade of the `chrony` package does not overwrite it.

### What a lagging clock breaks
| What | Consequence |
|----|--------|
| `apt update` / `upgrade` | does not work ("not valid yet") |
| TLS certificates | may show as "not yet valid" |
| Log and file times | the entries have the wrong time (in some of our outputs `2026-11-15 23:xx` is really ~10 hours later) |
| `cron` | a job runs when the **VM's** clock reaches the time, so the 03:00 backup may be missed |
| `fail2ban`, `find -mtime`, `journalctl --since` | time-dependent logic works incorrectly |
| The clock suddenly jumping forward | may run delayed cron jobs all at once |

### Prevention
- After the laptop wakes from sleep, if a strange `apt` or TLS error shows up: `timedatectl` and `chronyc tracking`.
- `makestep 1 -1` in the config (above), so that the clock corrects itself.

---

## Other real problems (in one place)
| Symptom | Cause and fix | Where it is described |
|----------|----------------------|-------------------|
| `Permission denied`, or SSH asks for a password | Electerm does not read `~/.ssh/`, the key must be set by hand; `sshd_config.d/50-cloud-init.conf` may re-enable password login | [Task 4](tasks/task4.md) |
| The backup script asks for a password (in cron) | `~/.pgpass` (`chmod 600`) and `pg_dump -w` | [Task 11](tasks/task11.md) |
| `journalctl _COMM=sshd` is empty | on the new Ubuntu the process is `sshd-session`; `lastb` does not exist | [Task 13](tasks/task13.md) |
| `no configuration file provided` | `docker compose` must be run from `~/docker-app` or with the `-f` flag | [Task 15](tasks/task15.md) |
| Adminer: `password authentication failed` | Postgres takes the password only when the volume is first created | [Task 15](tasks/task15.md) |
| `app.test` returns `200 OK` but shows `mgawm` | the proxy's `server` block was not in an enabled file; compare `<title>` and `Content-Length` | [Task 16](tasks/task16.md) |
| `curl: (7)` on 443, `ss` empty | the `ssl_certificate` lines ended up in the wrong `server` block | [Task 17](tasks/task17.md) |
| `unknown directive "sudo"` / `"EOFserver"` in nginx | the `sudo tee ... <<EOF` command was typed into nano as text | [Task 17](tasks/task17.md) |
| `Author identity unknown`; branch `master` | `git config` should have been run before `git init` | [Task 18](tasks/task18.md) |
| The page is old after `deploy.sh` | `up -d` does not notice a change to a bind-mounted file: `restart web` | [Task 19](tasks/task19.md) |
| The first line of `ps aux` is `ps` itself (150% CPU) | the percentage of a freshly started process is misleading | [Task 20](tasks/task20.md) |
| `docker system df`: `RECLAIMABLE 99%` | misleading; delete a specific image, not `prune -a` | [Task 21](tasks/task21.md) |
| `fail2ban`: `Journal matches ... _COMM=sshd` | the config output is not enough; we check for real with `Total failed` | [Task 23](tasks/task23.md) |
| `apt`: `Waiting for cache lock ... held by unattended-upgr` | `unattended-upgrades` was installing packages in the background and held the `dpkg` lock: `apt` waits by itself, do not stop it | [Task 23](tasks/task23.md) |
| Electerm sync: `404 Not Found`; `handshake timeout` | the Gist ID was wrong; on the phone use `100.x`, not `192.168.56.10` | [Access from the phone](setup/phone-access.md) |
