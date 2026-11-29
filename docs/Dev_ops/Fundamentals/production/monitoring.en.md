# Monitoring

!!! warning "Note"
    A description of the lab. See the [main page](index.md).

| Practice | Status | Source |
|---|---|---|
| htop, glances, Netdata | 🧪 Lab (Task 20) | [Task 20](../tasks/task20.md) |
| Disk monitoring | 🧪 Lab (Task 21) | [Task 21](../tasks/task21.md) |
| Prometheus + Grafana | 🗓️ Planned | not done yet |

```mermaid
flowchart LR
    A["htop / glances / Netdata"] --> B["CPU, RAM, disk, network"]
    B --> C["Assessment"]
    P["🗓️ Prometheus + Grafana"] -.-> B
```
