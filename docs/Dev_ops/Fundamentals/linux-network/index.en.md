# Linux: networking practice (lectures 9-10)

> **Who it is for:** you have finished the two previous practices and need to complete 25 networking tasks: IP, subnets, DNS, `ping`, `ss`, HTTP, `curl`, a service and troubleshooting.
> **How to use it:** type the commands yourself. Each task has the command, the **why** and **what you should see**.

| Mark | Meaning |
|---|---|
| 🔴 | Know it by heart |
| 💡 | Why we do it |
| ✅ | What we got |
| ⚠️ | A mistake we actually made |

## Our lab network

```mermaid
flowchart TB
    NET(("Internet")) --- GW["VirtualBox NAT<br>gateway 10.0.2.2, DNS 10.0.2.3"]
    GW ---|"enp0s3: 10.0.2.15/24"| VM["VM (Ubuntu Server)<br>lo: 127.0.0.1"]
    VM ---|"enp0s8: 192.168.56.102/24"| HOST["laptop 192.168.56.1<br>SSH: VM port 22"]
```

## Before you start

Take a VirtualBox **snapshot**. Then check the tools:

```bash
for c in ip dig nslookup ping traceroute ss nc curl python3 ipcalc; do command -v $c >/dev/null && echo "OK $c" || echo "missing $c"; done
```

If something is missing:

```bash
sudo apt update && sudo apt install -y bind9-dnsutils traceroute netcat-openbsd ipcalc curl
```
