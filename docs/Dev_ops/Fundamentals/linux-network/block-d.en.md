# Block D: ping, traceroute, ss (10-13)

## Task 10: three pings

```bash
for ip in 127.0.0.1 10.0.2.2 1.1.1.1; do ping -c 4 $ip; done | tee -a $D
```

| Address | Avg RTT | Loss |
|---|---|---|
| `127.0.0.1` | 0.084 ms | 0% |
| `10.0.2.2` (gateway) | 0.518 ms | 0% |
| `1.1.1.1` | 3.171 ms | 0% |

💡 The farther, the larger the RTT. If one does not answer, note it and go on: some devices block `ping`.

## Task 11: packet size

```bash
ping -c 4 1.1.1.1; ping -c 4 -s 1400 1.1.1.1
```

✅ 3.272 ms at 64 bytes, 3.372 ms at 1408 bytes, 0% loss. Practically unchanged.

## Task 12: traceroute

```bash
traceroute example.com | tee -a $D
```

✅ The first hop `10.0.2.2` is the VM's gateway. Then the home router, the provider, and the target at hop 8. `* * *` on hops 3 and 4.

🔴 `* * *` means that hop did not answer. The path is not broken if later hops appear.

💡 `traceroute` output shows your home network and provider. Hide it before sharing.

## Task 13: sockets

```bash
sudo ss -tlnp; sudo ss -ulnp
sudo ss -tnp state established
```

| Local | Process |
|---|---|
| `0.0.0.0:22` TCP | `sshd` (and `systemd`) |
| `127.0.0.53:53` TCP and UDP | `systemd-resolve` |
| `127.0.0.1:323` UDP | `chronyd` |
| `:68` UDP | `systemd-network` (DHCP client) |

✅ SSH connection: `192.168.56.102:22` (VM) and `192.168.56.1:<temporary port>` (laptop).

🔴 `t` TCP, `u` UDP, `l` listening, `n` numeric, `p` process.
