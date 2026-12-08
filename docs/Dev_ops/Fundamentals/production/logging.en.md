# Logging

!!! warning "Note"
    A description of the lab. See the [main page](index.md).

| Practice | Status | Source |
|---|---|---|
| Log analysis | 🧪 Lab (Task 13) | [Task 13](../tasks/task13.md) |
| logrotate | 🧪 Lab (according to Task 13/21) | [Task 21](../tasks/task21.md) |

```mermaid
flowchart LR
    S["Services"] --> L["/var/log, journald"] --> R["logrotate"] --> A["grep / journalctl"]
```

**Foundation:** [Cheat Sheet: text and search](../linux/cheatsheet.md).
