# Backup and recovery

!!! warning "Note"
    A description of the lab. See the [main page](index.md).

| Practice | Status | Source |
|---|---|---|
| `pg_dump` backup script, 7-day retention, `tar.gz` | 🧪 Lab (Task 11) | [Task 11](../tasks/task11.md) |
| Automation with cron | 🧪 Lab (Task 12) | [Task 12](../tasks/task12.md) |
| Archive encryption, off-site copy | 📘 Documented example | [Cheat Sheet](../linux/cheatsheet.md) |

```mermaid
flowchart LR
    C["cron"] --> S["backup.sh"] --> D["pg_dump"] --> T["tar.gz"] --> R["retention 7 days"]
```

**Principle:** a backup counts as complete only once restoring it has been tested (see [Disaster Recovery](disaster-recovery.md)).
