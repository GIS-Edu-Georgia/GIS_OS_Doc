# Block A: the VM network (1-3)

## Task 01: folder and file

```bash
mkdir -p /srv/linux-practice/files/network
D=/srv/linux-practice/files/network/diagnostics.txt
```

💡 `| tee -a $D` prints the result and appends it to the file. `$D` exists only **in this session**.

⚠️ In a new SSH session `$D` did not exist and we got `$D: ambiguous redirect`. Fix: define the variable again.

## Task 02: interfaces and routes

```bash
ip -br addr | tee -a $D; ip route | tee -a $D
ip -6 addr show enp0s3 | tee -a $D
```

| Interface | Address | Purpose |
|---|---|---|
| `lo` | `127.0.0.1/8` | the machine talks to itself |
| `enp0s3` | `10.0.2.15/24` | way out to the Internet (NAT) |
| `enp0s8` | `192.168.56.102/24` | SSH from the laptop (host-only) |

✅ `default via 10.0.2.2 dev enp0s3`. `enp0s3` also has IPv6: `fd17:...` (private) and `fe80::...` (link-local, same segment only).

🔴 The **default gateway** gets the packet when the destination is not on the local network.

## Task 03: private or public, DHCP or static

```bash
ip -4 addr show enp0s3 | tee -a $D
sudo cat /etc/netplan/*.yaml | tee -a $D
ip -4 addr show enp0s8; networkctl status enp0s8 --no-pager
```

🔴 Private ranges: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.

✅ `10.0.2.15` is private and obtained by DHCP: `dynamic`, `dhcp4: true`, `proto dhcp`. `enp0s8` is not in netplan, but it is DHCP too (`acquired from 192.168.56.100`).

💡 netplan identifies the interface by `macaddress`. If a new MAC is generated when you move the VM, the network may not come up.
