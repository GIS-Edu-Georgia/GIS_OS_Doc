# Disaster Recovery

!!! warning "Note"
    A description of the lab. See the [main page](index.md).

| Practice | Status | Source |
|---|---|---|
| Restoring a `pg_dump` on a new VM | 🧪 Lab (according to Task 24) | [Task 24](../tasks/task24.md) |
| Automated DR tests | 🗓️ Planned | not done yet |

```mermaid
flowchart LR
    A["backup"] --> B["new VM"] --> C["restore"] --> D["verify"]
```

**Why on a new VM:** only a clean environment proves that the backup contains everything needed.
