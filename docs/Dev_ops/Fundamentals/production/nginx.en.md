# Nginx

!!! warning "Note"
    A description of the lab; `example.com` and `192.0.2.x` are placeholders. See the [main page](index.md).

| Practice | Status | Source |
|---|---|---|
| Nginx installation | 🧪 Lab (Task 8) | [Task 8](../tasks/task8.md) |
| Deploying a site | 🧪 Lab (Task 9) | [Task 9](../tasks/task9.md) |
| Reverse proxy | 🧪 Lab (Task 16) | [Task 16](../tasks/task16.md) |
| TLS (`openssl req -x509`, self-signed) | 🧪 Lab (Task 17) | [Task 17](../tasks/task17.md) |
| HTTP→HTTPS redirect | 📘 Documented example | below |

```nginx
# 📘 a documented example (not deployed)
server {
    listen 80;
    server_name example.com;
    return 301 https://$host$request_uri;
}
```

```mermaid
flowchart LR
    R["Request"] --> N{"server_name"}
    N -->|app.test| P["proxy_pass 127.0.0.1:8080"]
    N -->|other| S["Static files"]
```

**Lesson:** a `curl -I` 200 OK does not prove it is the right site; compare the `<title>` (see Task 16).
