# Architecture

!!! warning "Note"
    This describes a teaching lab, not a public production system (see the [main page](index.md)). Addresses: the placeholder `192.0.2.x`.

## Components and status

| Component | Status | Source |
|---|---|---|
| Ubuntu Server VM | 🧪 Lab | [Task 1](../tasks/task1.md) |
| SSH | 🧪 Lab | [Task 4](../tasks/task4.md) |
| ufw firewall | 🧪 Lab | [Task 7](../tasks/task7.md) |
| Nginx + website | 🧪 Lab | [Task 8](../tasks/task8.md), [Task 9](../tasks/task9.md) |
| PostgreSQL | 🧪 Lab | [Task 10](../tasks/task10.md) |
| Docker app | 🧪 Lab | [Task 14](../tasks/task14.md), [Task 15](../tasks/task15.md) |
| Reverse proxy, self-signed TLS | 🧪 Lab | [Task 16](../tasks/task16.md), [Task 17](../tasks/task17.md) |
| Git and `deploy.sh` | 🧪 Lab | [Task 18](../tasks/task18.md), [Task 19](../tasks/task19.md) |
| Backup, cron, DR | 🧪 Lab | [Task 11](../tasks/task11.md), [Task 12](../tasks/task12.md), [Task 24](../tasks/task24.md) |
| Prometheus, Grafana | 🗓️ Planned | not done yet |
| Ansible, certbot | 🗓️ Planned | not done yet |

```mermaid
flowchart LR
    C["Client<br>192.0.2.10"] -->|80/443| N["Nginx<br>192.0.2.20"]
    N -->|127.0.0.1:8080| W["Docker: web"]
    W --- DB["Docker: db<br>(PostgreSQL)"]
    N --> S["Static site<br>/var/www"]
```

**Why this design:** only Nginx is reachable from outside; the application is bound to `127.0.0.1`, so it is not directly visible from outside. This is the simplest security principle: a single entry point.
