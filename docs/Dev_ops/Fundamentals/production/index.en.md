# Production architecture (teaching lab)

!!! warning "Important note"
    This section is a **teaching lab and reference**. It does **not** mean that a real public production system has been deployed. All addresses are placeholders (`192.0.2.x`, `example.com`); these pages contain no secrets, keys or administration links.

## Status markers

| Marker | Meaning |
|---|---|
| 🧪 **Lab (Task N)** | done on the author's lab VM, according to the page of the corresponding task. Where it says "according to Task N", this page does not itself verify the VM |
| 📘 **Documented example** | a reference configuration, **not deployed** |
| 🗓️ **Planned** | planned, not done yet |

## Overall diagram

```mermaid
flowchart TB
    U["User"] --> FW["🧪 ufw: 22/80/443<br>(Task 7)"]
    FW --> NG["🧪 Nginx reverse proxy + self-signed TLS<br>(Task 16, 17)"]
    NG --> APP["🧪 Docker app<br>(Task 14, 15)"]
    APP --> DB["🧪 PostgreSQL<br>(Task 10)"]
    DEV["Developer"] -->|git| GIT["🧪 Git + deploy.sh<br>(Task 18, 19)"]
    GIT --> APP
    DB --> BK["🧪 pg_dump + tar.gz, cron<br>(Task 11, 12)"]
    BK --> DR["🧪 Restore test<br>(Task 24)"]
    MON["🧪 htop/glances/Netdata (Task 20)<br>🗓️ Prometheus + Grafana"] -.-> APP
```

## Pages

| Page | Topic |
|---|---|
| [Architecture](architecture.md) | components and flows |
| [Linux server](linux-server.md) | base system, users, updates |
| [Networking](networking.md) | addresses, firewall |
| [Security](security.md) | SSH, fail2ban, audit |
| [Docker infrastructure](docker-infrastructure.md) | containers |
| [Nginx](nginx.md) | web server, reverse proxy, TLS |
| [CI/CD](cicd.md) | deploy script, pipeline |
| [Monitoring](monitoring.md) | resources |
| [Logging](logging.md) | logs |
| [Backup and recovery](backup-recovery.md) | backups |
| [Disaster Recovery](disaster-recovery.md) | failure test |
