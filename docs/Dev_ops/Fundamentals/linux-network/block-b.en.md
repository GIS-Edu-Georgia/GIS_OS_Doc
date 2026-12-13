# Block B: subnets (4-6)

## The box method

`192.168.10.X` is a street with 256 houses. The prefix says what size of box it is cut into.

| Prefix | Box size | Last mask number |
|---|---|---|
| `/24` | 256 | 0 |
| `/25` | 128 | 128 |
| `/26` | 64 | 192 |
| `/27` | 32 | 224 |
| `/28` | 16 | 240 |

🔴 In a box the **first** number is the network address, the **last** is broadcast, hosts are in between. Hosts = size - 2. Mask = 256 - size.

```mermaid
flowchart LR
    A["box 1<br>0-63"] --- B["box 2<br>64-127<br>.70 is here"] --- C["box 3<br>128-191<br>.130 is here"] --- D["box 4<br>192-255"]
```

## Task 04: 192.168.10.64/26

| What | Answer |
|---|---|
| mask | `255.255.255.192` |
| network | `192.168.10.64` |
| broadcast | `192.168.10.127` |
| usable | `.65` - `.126` |
| hosts | `62` |

## Task 05: same subnet?

`.70` is in box 2 (network `.64`), `.130` in box 3 (network `.128`). **Different subnets.**

## Task 06: split 10.20.30.0/24 into three

Start with the biggest.

| Needed | Network | Usable | Holds |
|---|---|---|---|
| 100 | `10.20.30.0/25` | `.1` - `.126` | 126 |
| 50 | `10.20.30.128/26` | `.129` - `.190` | 62 |
| 20 | `10.20.30.192/27` | `.193` - `.222` | 30 |

```bash
for n in 192.168.10.64/26 192.168.10.70/26 192.168.10.130/26 10.20.30.0/25 10.20.30.128/26 10.20.30.192/27; do echo "== $n =="; ipcalc -n -b $n; done | tee -a $D
```

✅ `ipcalc` `Network`, `HostMin`, `HostMax`, `Broadcast` matched all six. The ranges do not overlap.
