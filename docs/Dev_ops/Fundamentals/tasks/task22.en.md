# Task 22 — Network Diagnostics

🔍 Listening Ports — viewing the open ports

To see which service is waiting for connections
(for example: SSH → 22, Netdata → 19999), use the ss command
(a modern and fast alternative to netstat):

```bash
sudo ss -tunlp
```

📖 The flags explained

- `-t` — TCP connections
- `-u` — UDP connections
- `-n` — numeric addresses (port numbers)
- `-l` — only listening ports
- `-p` — the name and PID of the process using the port

**Viewing the active connections.** If you want to see who is connected to your server right now (for example, your own browser on Netdata), use the same command without the l (listening) flag: <br>
```Bash
sudo ss -tunp
``` 
This shows you the Established connections. In the Foreign Address column you will see the IP of the computer that is connecting to your server.

**An alternative: lsof (List Open Files).** In Linux "everything is a file", network sockets included. lsof helps you see which program has an internet connection open:
```Bash
sudo lsof -i -P -n
```

- `-i`: only internet (network) files
- `-P`: show ports as numbers (not as service names)
- `-n`: show IP addresses (without DNS)

**Using netstat (the classic method).** Many administrators still use netstat. If you have it installed (`sudo apt install net-tools`), you can run:
```Bash
sudo netstat -plntu
```

A summary for the task:

| Command | What does it show? |
|---|---|
| `ss -tlpn` | which services are listening on ports (TCP) |
| `ss -tan` | absolutely all connections (active + listening) |
| `lsof -i :80` | which process sits on a specific port (e.g. 80) |

```console
k@devserver:~$ sudo ss -tunlp
Netid State  Recv-Q Send-Q         Local Address:Port  Peer Address:PortProcess
udp   UNCONN 0      0                  127.0.0.1:8125       0.0.0.0:*    users:(("netdata",pid=147776,fd=57))
udp   UNCONN 0      0                 127.0.0.54:53         0.0.0.0:*    users:(("systemd-resolve",pid=18791,fd=16))
udp   UNCONN 0      0              127.0.0.53%lo:53         0.0.0.0:*    users:(("systemd-resolve",pid=18791,fd=14))
udp   UNCONN 0      0      192.168.56.101%enp0s3:68         0.0.0.0:*    users:(("systemd-network",pid=18146,fd=23))
udp   UNCONN 0      0           10.0.3.15%enp0s8:68         0.0.0.0:*    users:(("systemd-network",pid=18146,fd=26))
tcp   LISTEN 0      4096                 0.0.0.0:8080       0.0.0.0:*    users:(("docker-proxy",pid=110692,fd=8))
tcp   LISTEN 0      4096                 0.0.0.0:8081       0.0.0.0:*    users:(("docker-proxy",pid=110561,fd=8))
tcp   LISTEN 0      4096               127.0.0.1:8125       0.0.0.0:*    users:(("netdata",pid=147776,fd=61))
tcp   LISTEN 0      5                  127.0.0.1:61209      0.0.0.0:*    users:(("glances",pid=132757,fd=4))
tcp   LISTEN 0      4096                 0.0.0.0:19999      0.0.0.0:*    users:(("netdata",pid=147776,fd=6))
tcp   LISTEN 0      511                  0.0.0.0:443        0.0.0.0:*    users:(("nginx",pid=91368,fd=6),("nginx",pid=91367,fd=6),("nginx",pid=91366,fd=6),("nginx",pid=91365,fd=6),("nginx",pid=91364,fd=6))
tcp   LISTEN 0      128                127.0.0.1:4317       0.0.0.0:*    users:(("otel-plugin",pid=148292,fd=10))
tcp   LISTEN 0      4096           127.0.0.53%lo:53         0.0.0.0:*    users:(("systemd-resolve",pid=18791,fd=15))
tcp   LISTEN 0      4096                 0.0.0.0:22         0.0.0.0:*    users:(("sshd",pid=7361,fd=3),("systemd",pid=1,fd=225))
tcp   LISTEN 0      511                  0.0.0.0:80         0.0.0.0:*    users:(("nginx",pid=91368,fd=5),("nginx",pid=91367,fd=5),("nginx",pid=91366,fd=5),("nginx",pid=91365,fd=5),("nginx",pid=91364,fd=5))
tcp   LISTEN 0      4096              127.0.0.54:53         0.0.0.0:*    users:(("systemd-resolve",pid=18791,fd=17))
tcp   LISTEN 0      200                127.0.0.1:5432       0.0.0.0:*    users:(("postgres",pid=43966,fd=6))
tcp   LISTEN 0      128                127.0.0.1:6010       0.0.0.0:*    users:(("sshd",pid=123104,fd=8))
tcp   LISTEN 0      4096                    [::]:8080          [::]:*    users:(("docker-proxy",pid=110699,fd=8))
tcp   LISTEN 0      4096                    [::]:8081          [::]:*    users:(("docker-proxy",pid=110567,fd=8))
tcp   LISTEN 0      4096                    [::]:19999         [::]:*    users:(("netdata",pid=147776,fd=8))
tcp   LISTEN 0      4096                    [::]:22            [::]:*    users:(("sshd",pid=7361,fd=4),("systemd",pid=1,fd=227))
tcp   LISTEN 0      128                    [::1]:6010          [::]:*    users:(("sshd",pid=123104,fd=7))
```

🔗 Active Connections

If you want to see who is currently connected to the server:

Active connections
```console
k@devserver:~$ sudo ss -tunp
Netid          State          Recv-Q          Send-Q                    Local Address:Port                    Peer Address:Port           Process
tcp            ESTAB          0               0                        192.168.56.101:22                      192.168.56.1:63218           users:(("sshd",pid=34219,fd=4),("sshd",pid=34097,fd=4))
tcp            ESTAB          0               0                        192.168.56.101:22                      192.168.56.1:55940           users:(("sshd",pid=123173,fd=4),("sshd",pid=122987,fd=4))
tcp            ESTAB          0               0                        192.168.56.101:22                      192.168.56.1:55939           users:(("sshd",pid=123104,fd=4),("sshd",pid=122985,fd=4))
k@devserver:~$
```


📂 An alternative — lsof (List Open Files)

In Linux "everything is a file", network sockets included.
```bash
sudo lsof -i -P -n
```
📖 Flags

-i — only network files

-P — port numbers

-n — without DNS

```console
k@devserver:~$ sudo lsof -i -P -n
COMMAND      PID            USER   FD   TYPE DEVICE SIZE/OFF NODE NAME
systemd        1            root  225u  IPv4   8390      0t0  TCP *:22 (LISTEN)
systemd        1            root  227u  IPv6   8392      0t0  TCP *:22 (LISTEN)
sshd        7361            root    3u  IPv4   8390      0t0  TCP *:22 (LISTEN)
sshd        7361            root    4u  IPv6   8392      0t0  TCP *:22 (LISTEN)
systemd-n  18146 systemd-network   23u  IPv4 410498      0t0  UDP 192.168.56.101:68
systemd-n  18146 systemd-network   26u  IPv4 156213      0t0  UDP 10.0.3.15:68
systemd-r  18791 systemd-resolve   14u  IPv4  27531      0t0  UDP 127.0.0.53:53
systemd-r  18791 systemd-resolve   15u  IPv4  27532      0t0  TCP 127.0.0.53:53 (LISTEN)
systemd-r  18791 systemd-resolve   16u  IPv4  27533      0t0  UDP 127.0.0.54:53
systemd-r  18791 systemd-resolve   17u  IPv4  27534      0t0  TCP 127.0.0.54:53 (LISTEN)
sshd       34097            root    4u  IPv4  51768      0t0  TCP 192.168.56.101:22->192.168.56.1:63218 (ESTABLISHED)
sshd       34219               k    4u  IPv4  51768      0t0  TCP 192.168.56.101:22->192.168.56.1:63218 (ESTABLISHED)
postgres   43966        postgres    6u  IPv4  63802      0t0  TCP 127.0.0.1:5432 (LISTEN)
nginx      91364            root    5u  IPv4 119330      0t0  TCP *:80 (LISTEN)
nginx      91364            root    6u  IPv4 119331      0t0  TCP *:443 (LISTEN)
nginx      91365        www-data    5u  IPv4 119330      0t0  TCP *:80 (LISTEN)
nginx      91365        www-data    6u  IPv4 119331      0t0  TCP *:443 (LISTEN)
nginx      91366        www-data    5u  IPv4 119330      0t0  TCP *:80 (LISTEN)
nginx      91366        www-data    6u  IPv4 119331      0t0  TCP *:443 (LISTEN)
nginx      91367        www-data    5u  IPv4 119330      0t0  TCP *:80 (LISTEN)
nginx      91367        www-data    6u  IPv4 119331      0t0  TCP *:443 (LISTEN)
nginx      91368        www-data    5u  IPv4 119330      0t0  TCP *:80 (LISTEN)
nginx      91368        www-data    6u  IPv4 119331      0t0  TCP *:443 (LISTEN)
docker-pr 110561            root    8u  IPv4 152359      0t0  TCP *:8081 (LISTEN)
docker-pr 110567            root    8u  IPv6 153741      0t0  TCP *:8081 (LISTEN)
docker-pr 110692            root    8u  IPv4 152486      0t0  TCP *:8080 (LISTEN)
docker-pr 110699            root    8u  IPv6 152487      0t0  TCP *:8080 (LISTEN)
sshd      122985            root    4u  IPv4 190143      0t0  TCP 192.168.56.101:22->192.168.56.1:55939 (ESTABLISHED)
sshd      122987            root    4u  IPv4 190156      0t0  TCP 192.168.56.101:22->192.168.56.1:55940 (ESTABLISHED)
sshd      123104               k    4u  IPv4 190143      0t0  TCP 192.168.56.101:22->192.168.56.1:55939 (ESTABLISHED)
sshd      123104               k    7u  IPv6 190988      0t0  TCP [::1]:6010 (LISTEN)
sshd      123104               k    8u  IPv4 190989      0t0  TCP 127.0.0.1:6010 (LISTEN)
sshd      123173               k    4u  IPv4 190156      0t0  TCP 192.168.56.101:22->192.168.56.1:55940 (ESTABLISHED)
glances   132757            root    4u  IPv4 209344      0t0  TCP 127.0.0.1:61209 (LISTEN)
netdata   147776         netdata    6u  IPv4 241528      0t0  TCP *:19999 (LISTEN)
netdata   147776         netdata    8u  IPv6 241529      0t0  TCP *:19999 (LISTEN)
netdata   147776         netdata   57u  IPv4 248938      0t0  UDP 127.0.0.1:8125
netdata   147776         netdata   61u  IPv4 248939      0t0  TCP 127.0.0.1:8125 (LISTEN)
otel-plug 148292         netdata   10u  IPv4 249003      0t0  TCP 127.0.0.1:4317 (LISTEN)
k@devserver:~$
```

📡 An alternative — netstat (the classic method)
```bash
sudo apt install net-tools
```
```bash
sudo netstat -plntu
```

The netstat alternative

```console
k@devserver:~$ sudo netstat -plntu
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
tcp        0      0 0.0.0.0:8080            0.0.0.0:*               LISTEN      110692/docker-proxy
tcp        0      0 0.0.0.0:8081            0.0.0.0:*               LISTEN      110561/docker-proxy
tcp        0      0 127.0.0.1:8125          0.0.0.0:*               LISTEN      147776/netdata
tcp        0      0 127.0.0.1:61209         0.0.0.0:*               LISTEN      132757/python3
tcp        0      0 0.0.0.0:19999           0.0.0.0:*               LISTEN      147776/netdata
tcp        0      0 0.0.0.0:443             0.0.0.0:*               LISTEN      91364/nginx: master
tcp        0      0 127.0.0.1:4317          0.0.0.0:*               LISTEN      148292/otel-plugin
tcp        0      0 127.0.0.53:53           0.0.0.0:*               LISTEN      18791/systemd-resol
tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      1/systemd
tcp        0      0 0.0.0.0:80              0.0.0.0:*               LISTEN      91364/nginx: master
tcp        0      0 127.0.0.54:53           0.0.0.0:*               LISTEN      18791/systemd-resol
tcp        0      0 127.0.0.1:5432          0.0.0.0:*               LISTEN      43966/postgres
tcp        0      0 127.0.0.1:6010          0.0.0.0:*               LISTEN      123104/sshd: k@pts/
tcp6       0      0 :::8080                 :::*                    LISTEN      110699/docker-proxy
tcp6       0      0 :::8081                 :::*                    LISTEN      110567/docker-proxy
tcp6       0      0 :::19999                :::*                    LISTEN      147776/netdata
tcp6       0      0 :::22                   :::*                    LISTEN      1/systemd
tcp6       0      0 ::1:6010                :::*                    LISTEN      123104/sshd: k@pts/
udp        0      0 127.0.0.1:8125          0.0.0.0:*                           147776/netdata
udp        0      0 127.0.0.54:53           0.0.0.0:*                           18791/systemd-resol
udp        0      0 127.0.0.53:53           0.0.0.0:*                           18791/systemd-resol
udp        0      0 192.168.56.101:68       0.0.0.0:*                           18146/systemd-netwo
udp        0      0 10.0.3.15:68            0.0.0.0:*                           18146/systemd-netwo
k@devserver:~$
```

---

## The updated version: network diagnostics on the new VM

**The goal:** know exactly which port is open, which service listens on it and which connections are active. Every command only reads.

```mermaid
flowchart TD
    subgraph OUT["visible from outside (0.0.0.0 / [::])"]
        SSH["22 sshd"]
        H80["80 nginx"]
        H443["443 nginx"]
    end
    subgraph LOCAL["only inside the VM (127.0.0.1)"]
        DP["8080 docker-proxy → Docker web"]
        PG["5432 postgres (the host's)"]
        CD["40983 containerd"]
    end
    subgraph TS["only tailscale0"]
        T1["62808 · 47445 tailscaled"]
    end
    UFW["ufw: ALLOW 22, 80, 443"] --> OUT
    H["host 192.168.56.1<br>phone 100.a.b.c"] --> UFW
    LOCAL -.->|"unreachable from outside"| H
```

### 1. Who listens on what (`sudo ss -tlnp`)
```text
LISTEN  127.0.0.1:5432     postgres
LISTEN  0.0.0.0:22         sshd
LISTEN  0.0.0.0:80         nginx
LISTEN  0.0.0.0:443        nginx
LISTEN  127.0.0.1:8080     docker-proxy
LISTEN  127.0.0.53%lo:53   systemd-resolve   (local DNS)
LISTEN  127.0.0.1:40983    containerd
LISTEN  100.x.y.z%tailscale0:62808   tailscaled
LISTEN  [::]:22 / [::]:80 / [::]:443     the same services on IPv6
```

| Address | What it means |
|-----------|-------------|
| `0.0.0.0:22` / `[::]:22` | listens on **all** interfaces: visible from outside (IPv4 and IPv6). ufw decides whom to let in |
| `127.0.0.1:8080` | only **inside the VM**: unreachable from outside (Task 16's hardening) |
| `100.x.y.z%tailscale0:...` | only on the Tailscale interface |
| `127.0.0.53%lo:53` | `systemd-resolved`'s local DNS cache |

| Flag | Why |
|-------|-------|
| `-t` / `-u` | TCP / UDP |
| `-l` | only listening sockets |
| `-n` | numbers instead of names (fast, and needs no DNS) |
| `-p` | which process (`sudo` is needed to see other users' processes) |

!!! info "An important finding: two PostgreSQL instances"
    The `postgres` process listening on `127.0.0.1:5432` is the one we installed **on the host** (Task 10). Docker's `db` container has no port published outside (in `docker compose ps`, `5432/tcp` is only on the internal network). So we have two independent DBs, both closed from outside. The host's Postgres is bound only to `127.0.0.1`, so it is not visible from the network.

### 2. UDP and system ports
```text
udp  127.0.0.53%lo:53       systemd-resolve
udp  10.0.2.15%enp0s3:68    systemd-network (DHCP client)
udp  127.0.0.1:323          chronyd (time synchronisation, NTP)
udp  0.0.0.0:41641          tailscaled (WireGuard)
```
`41641/udp` is open on `0.0.0.0`; this is Tailscale's tunnel, and it needs no separate rule in ufw.

### 3. Active connections (`ss -tn state established`)
```text
10.0.2.15:52326        → 192.200.0.112:443     (outgoing HTTPS, Tailscale/updates)
10.0.2.15:54284        → 199.165.136.101:443   (outgoing HTTPS)
192.168.56.10:22       ← 192.168.56.1:52772    (SSH from the host)
192.168.56.10:22       ← 192.168.56.1:48200    (SSH from the host)
100.x.y.z:22       ← 100.a.b.c:56654    (SSH from the phone, via Tailscale)
10.0.2.15:40722        → 185.40.234.176:443    (outgoing HTTPS)
```
All six connections are known: three SSH sessions (two from the host, one from the phone) and three outgoing HTTPS (Tailscale's control server and system updates). There is no unknown connection. `ss -s` overall: `TCP: 26 (estab 6, closed 7 ...)`. <br>

!!! tip "How to check who is who"
    We recognise the phone's session by the address `100.a.b.c` (the Tailscale IP), and the host's sessions by `192.168.56.1` (the Host-Only network's gateway). For an unknown outside IP, `whois IP` or `last`/`journalctl -u ssh` will help.

### 4. The firewall (`sudo ufw status numbered`)
```text
[ 1] 22/tcp   ALLOW IN  Anywhere        [ 4] 22/tcp (v6)  ALLOW IN  Anywhere (v6)
[ 2] 80/tcp   ALLOW IN  Anywhere        [ 5] 80/tcp (v6)  ALLOW IN  Anywhere (v6)
[ 3] 443/tcp  ALLOW IN  Anywhere        [ 6] 443/tcp (v6) ALLOW IN  Anywhere (v6)
```
Three open ports (22, 80, 443), on both IPv4 and IPv6; the rest is closed. This matches the `ss` list: every `0.0.0.0` port is allowed in ufw.

### 5. Checking the ports with `nc`
From two places: **from the host** (from outside, the real picture) and **from the VM** (from itself). <br>

```text
k@hostpc:~$ nc -zv -w 2 192.168.56.10 22 80 443 8080 5432
Connection to 192.168.56.10 22 port [tcp/ssh] succeeded!
Connection to 192.168.56.10 80 port [tcp/http] succeeded!
Connection to 192.168.56.10 443 port [tcp/https] succeeded!
nc: connect to 192.168.56.10 port 8080 (tcp) timed out: Operation now in progress
nc: connect to 192.168.56.10 port 5432 (tcp) timed out: Operation now in progress
```
From the host only 22, 80 and 443 are open. 8080 and 5432 **timed out**: `ufw` silently drops the packet, so no answer comes at all, and an attacker does not even learn that the port exists. <br>

```text
k@myubuntuserver:~$ nc -zv -w 2 192.168.56.10 22 80 443 8080 5432
Connection to 192.168.56.10 22 port [tcp/ssh] succeeded!
Connection to 192.168.56.10 80 port [tcp/http] succeeded!
Connection to 192.168.56.10 443 port [tcp/https] succeeded!
nc: connect to 192.168.56.10 port 8080 (tcp) failed: Connection refused
nc: connect to 192.168.56.10 port 5432 (tcp) failed: Connection refused
```
From the VM the same two ports return **refused**: the VM connects to itself without going through `ufw`, and the kernel answers that nobody is listening on that address (8080 and 5432 are only on `127.0.0.1`). <br>

| Result | What it means |
|--------|-------------|
| `succeeded` | the port is open and the service answers |
| `Connection refused` | **nobody is listening** on the address; the answer comes immediately (local check) |
| `timed out` | **a firewall drops** the packet, or the address is unreachable: this is how 8080/5432 look from outside |

!!! tip "Why checking from two places matters"
    The same port gives different answers from the VM and from outside. For an outside observer the traffic goes through the firewall first, so only a test run from outside shows the real security. The conclusion: **from outside only 22, 80 and 443 are open**, as we wanted in `ufw`.

### 6. Interfaces, routing, DNS
```text
$ ip -br a
lo          UNKNOWN  127.0.0.1/8
enp0s3      UP       10.0.2.15/24        (NAT: internet)
enp0s8      UP       192.168.56.10/24    (Host-Only: link to the host)
tailscale0  UNKNOWN  100.x.y.z/32    (Tailscale)
br-15eb0478a22f UP   172.18.0.1/16       (Docker Compose network)
docker0     DOWN     172.17.0.1/16       (default Docker bridge, unused)
veth...     UP       (the containers' network cables, three)

$ ip route
default via 10.0.2.2 dev enp0s3 proto dhcp src 10.0.2.15 metric 100
192.168.56.0/24 dev enp0s8 proto kernel scope link src 192.168.56.10
172.18.0.0/16 dev br-15eb0478a22f ...
```

| Line | What it means |
|------|-------------|
| `default via 10.0.2.2` | the way out to the internet through VirtualBox NAT's gateway |
| `192.168.56.0/24 dev enp0s8` | the direct network to the host (SSH, browser) |
| `br-... 172.18.0.1/16` | `docker compose`'s internal network: web, db and adminer see each other by name here |
| three `veth` | one container = one virtual cable |

```text
$ ping -c 3 1.1.1.1
3 packets transmitted, 3 received, 0% packet loss, rtt avg 3.2 ms

$ ping -c 3 ubuntu.com
PING ubuntu.com (185.125.190.20) ...
3 packets transmitted, 3 received, 0% packet loss, rtt avg 80.9 ms

$ resolvectl status | head
Link 2 (enp0s3)  Current DNS Server: 10.0.2.3   DNS Servers: 10.0.2.3 fd17:625c:f037:2::3
Link 3 (enp0s8)  Current Scopes: none   Default Route: no
```

| Test | What it checks |
|-------|--------------|
| `ping 1.1.1.1` | the internet without a name (by IP): routing and NAT |
| `ping ubuntu.com` | **DNS**: the name was translated to an IP (`185.125.190.20`) |
| `resolvectl status` | the DNS server `10.0.2.3` (VirtualBox NAT's DNS); `enp0s8` does not use DNS (`Scopes: none`) |

If the first works and the second does not, the problem is DNS; if both fail, there is no internet or no gateway.

### Diagnostics: symptom → command
| Symptom | Command |
|----------|----------|
| "The port does not open" | `ss -tlnp 'sport = :PORT'`: is the service listening, and on which address |
| It listens, but I cannot reach it from outside | `sudo ufw status numbered` and the address (`127.0.0.1` or `0.0.0.0`) |
| There is no internet | `ip route` (do you have a default), `ping 1.1.1.1`, then `ping ubuntu.com` (DNS) |
| Who is connected | `ss -tn state established` |
| Which process holds the port | `sudo ss -tlnp 'sport = :80'` |
