# Docker infrastructure

!!! warning "Note"
    A description of the lab; addresses are placeholders. See the [main page](index.md).

| Practice | Status | Source |
|---|---|---|
| Docker installation | 🧪 Lab (Task 14) | [Task 14](../tasks/task14.md) |
| Containerized app (Compose) | 🧪 Lab (Task 15) | [Task 15](../tasks/task15.md) |
| `restart: unless-stopped` | 🧪 Lab (according to Task 15) | [Task 15](../tasks/task15.md) |

```mermaid
flowchart LR
    C["docker compose"] --> W["web (nginx)<br>127.0.0.1:8080"]
    C --> D["db (postgres)"]
    C --> A["adminer"]
```

**Why `127.0.0.1`:** the port is visible only locally; access from outside is controlled by Nginx.
