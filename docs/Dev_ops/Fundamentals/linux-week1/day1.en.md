# Day 1: logging in and getting to know the environment

## Task 01: the first login
```bash
ssh <user>@<vm-ip>
whoami; hostname; pwd; echo ~
cat /etc/os-release
uname -r
```
- ✅ We got all six pieces of information (user, hostname, current directory, home, distribution, kernel). In our lab: Ubuntu 26.04.1 LTS, kernel `7.0.0-43-generic`.
- 💡 **Explanation:** the client is my computer (the terminal), the server is the VM. The command **runs on the server**; only the result comes back to the client.

## Task 02: logging in with a key
```bash
ssh-keygen -t ed25519 -f ~/.ssh/linuxlab_ed25519 -C "linux-week1-lab"
ssh-copy-id -i ~/.ssh/linuxlab_ed25519.pub <user>@<vm-ip>
ssh -i ~/.ssh/linuxlab_ed25519 <user>@<vm-ip>
```
On the client, **append to the end** of `~/.ssh/config` (make a copy first!):
```bash
cp ~/.ssh/config ~/.ssh/config.bak
cat >> ~/.ssh/config <<'EOF'

# linux-week1 lab VM
Host linuxlab
    HostName <vm-ip>
    User <user>
    IdentityFile ~/.ssh/linuxlab_ed25519
    IdentitiesOnly yes
EOF
ssh linuxlab
```
Comparing the fingerprints:
```bash
ssh-keygen -lf ~/.ssh/linuxlab_ed25519.pub     # on the client
ssh-keygen -lf ~/.ssh/authorized_keys           # on the server: must match
```
- ✅ Both fingerprints are the same; `ssh linuxlab` logged us in without a password (with the passphrase); we also logged in from a second terminal.
- 💡 **Explanation:** the *private key* stays **on my (the client's) computer** and **is never given to anyone**. The *public key* is on the server (`authorized_keys`). The server sends a challenge, the client signs it with the private key, and the server verifies it with the public one. The private key never travels over the wire.
- ⚠️ We ran `>>` twice and `Host linuxlab` was written twice. We fixed it with `cp config.bak config` and appending once. `>>` **appends on every run**.
- ⚠️ `~/.ssh/` exists on both computers, but `config` is only on the client.

## Task 03: two sessions
```bash
mkdir linux-week1 && cd linux-week1
echo "hello from linux-week1" > hello.txt
# from the second session:
cat ~/linux-week1/hello.txt
```
- ✅ The second session read it; after `exit` in one of them the file remained.
- 💡 **Explanation:** a session is *a connection + a shell process*. The file is **on the disk**, so both sessions see the same file system, and closing a session does not delete the file.
- 💡 Here `>` creates the file (if it does not exist). `touch` was unnecessary.

## Task 04: the state of the system
```bash
cd ~/linux-week1
echo "== User ==" > system-info.txt;  whoami >> system-info.txt
echo "== Hostname ==" >> system-info.txt; hostname >> system-info.txt
echo "== OS ==" >> system-info.txt; cat /etc/os-release >> system-info.txt
echo "== Kernel ==" >> system-info.txt; uname -r >> system-info.txt
echo "== Disk free ==" >> system-info.txt; df -h >> system-info.txt
echo "== Folder size ==" >> system-info.txt; du -sh ~/linux-week1 >> system-info.txt
ps aux | grep bash
echo $$
```
- ✅ The file has all six headings + results; `echo $$` gives the PID of our shell, which shows up in `ps`.
- 💡 **Explanation:** *free space* = the space left on the disk (in our lab `/dev/sda2`: 25G in total, 16G free). *Folder size* = how much this folder takes up. A *process* = a running program (with its own PID); every SSH session has its own `bash` process.
- ⚠️ `ps aux | grep bash` also shows the `grep` itself.

## Task 05: exploring the file system
```bash
cd /; pwd; ls
cd /etc; pwd; ls
cd /var; pwd; ls
cd /tmp; pwd; ls
cd /usr; pwd; ls
cd /home; pwd; ls
```
| Directory | Purpose |
|---|---|
| 🔴 `/etc` | **system configuration** (e.g. `/etc/nginx/`) |
| 🔴 `/var` | **variable data**: logs (`/var/log`), databases |
| 🔴 `/tmp` | temporary files (cleared) |
| 🔴 `/usr` | **installed programs**, libraries (`/usr/bin`) |
| 🔴 `/home` | the user's personal files (`~`) |
- 💡 **Why we work in our own home:** there **I am the owner**, so I do not need `sudo` and cannot damage the system.
- ✅ We explored every directory without trouble; we had no access problems.

## Task 06: a diagram of an online shop (`system-map.txt`)
```mermaid
sequenceDiagram
    participant B as Browser
    participant D as DNS
    participant S as Server
    participant A as Application
    participant DB as Database
    B->>D: IP of shop.example?
    D-->>B: IP address
    B->>S: HTTPS request
    S->>A: hand over
    A->>DB: read data
    DB-->>A: data
    A-->>S: response
    S-->>B: HTTPS response (the page)
```
- 🔴 **DNS** translates a domain into an IP address. It is **a separate request** (the browser first asks DNS, then connects to the server).
- 🔴 **HTTP** is a request-response protocol (unencrypted). **HTTPS** is the same, **encrypted** (TLS), and it verifies the server's identity with a certificate.
- 🔴 **Development** creates the application, **Operations** makes sure it runs and keeps working, **DevOps** makes them work together and adds automation (CI/CD): it is a continuous cycle.
- 🔴 **Why being able to log in with SSH does not mean the site works:** SSH only checks that the server is on and that I can log in. The site depends on the web server, the application, the database, the firewall, DNS and the certificate. For example: SSH works, but Nginx is stopped: the site does not open.

---

**Previous:** [Command reference](commands.md) · **Next:** [Day 2](day2.md)
