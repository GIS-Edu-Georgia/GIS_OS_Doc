# Security

!!! warning "Note"
    A description of the lab. There are no keys, passwords or administration addresses here. See the [main page](index.md).

| Practice | Status | Source |
|---|---|---|
| SSH and key authentication | 🧪 Lab (Task 4) | [Task 4](../tasks/task4.md) |
| ufw | 🧪 Lab (Task 7) | [Task 7](../tasks/task7.md) |
| Security audit, fail2ban | 🧪 Lab (Task 23) | [Task 23](../tasks/task23.md) |
| TLS (self-signed) | 🧪 Lab (Task 17) | [Task 17](../tasks/task17.md) |
| Let's Encrypt / certbot | 🗓️ Planned | not done yet |

```mermaid
flowchart TD
    A["Access"] --> B["SSH: keys only"]
    B --> C["ufw: minimum ports"]
    C --> D["fail2ban: blocking"]
    D --> E["Audit"]
```

**The main lesson:** a config that appears in the logs is not proof: `fail2ban` was actually tested (see Task 23).
