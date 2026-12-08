# CI/CD

!!! warning "Note"
    A description of the lab. See the [main page](index.md).

| Practice | Status | Source |
|---|---|---|
| Git repository, deploy key | 🧪 Lab (Task 18) | [Task 18](../tasks/task18.md) |
| `deploy.sh` (flock, ff-only pull, health check) | 🧪 Lab (Task 19) | [Task 19](../tasks/task19.md) |
| GitHub Actions workflow | 📘 Documented example | [Task 27](../tasks/task27.md) |

```mermaid
flowchart LR
    G["git push"] --> D["deploy.sh"] --> P["git pull --ff-only"] --> U["compose up -d"] --> H["health check"]
```

**Why `flock` and `ff-only`:** `flock` blocks simultaneous deploys; `--ff-only` does not create an unexpected merge on the server.
