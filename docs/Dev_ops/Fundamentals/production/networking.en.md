# Networking

!!! warning "Note"
    A description of the lab; addresses are placeholders (`192.0.2.x`). See the [main page](index.md).

| Practice | Status | Source |
|---|---|---|
| NAT + Host-Only network in VirtualBox | 🧪 Lab (Task 2) | [Task 2](../tasks/task2.md) |
| Static IP (netplan) | 🧪 Lab (Task 3) | [Task 3](../tasks/task3.md) |
| Firewall (ufw) | 🧪 Lab (Task 7) | [Task 7](../tasks/task7.md) |
| Network diagnostics | 🧪 Lab (Task 22) | [Task 22](../tasks/task22.md) |

```mermaid
flowchart LR
    H["Host"] ---|Host-Only 192.0.2.0/24| VM["VM"]
    VM ---|NAT| I["Internet"]
```

**Why two adapters:** Host-Only gives a stable address for SSH from the host; NAT gives internet access for updates.
