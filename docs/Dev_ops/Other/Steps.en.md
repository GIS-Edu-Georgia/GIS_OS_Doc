# Module plan (Track B: GIS infrastructure)

## Module 1 – Fedora Server: foundation and security

- Installing Fedora Server Edition (physical/virtual)
- The dnf package manager and system updates
- Sudoers and the user hierarchy (the GIS Admin model)
- SSH hardening: key-based access, changing the port, forbidding root login
- Firewalld: managing zones and strict control of ports
- SELinux: security contexts for GIS services (enforcing mode)
- Fail2Ban integration with Fedora

## Module 2 – Podman: a new era of containerization

- Rootless Podman: security without root privileges
- Installing and setting up Podman-Compose
- Storage volumes: persisting data (PostGIS and GeoServer data)
- Container networking: isolated networks between services
- Auto-start: managing containers with systemd (Quadlets)
- Resource limits: restricting CPU and RAM for containers

## Module 3 – GIS backend & database (production-ready)

- PostGIS (PostgreSQL): an optimized GIS database
- Containerizing GeoServer (Tomcat tuning, Java memory limits)
- Environment variables: configuring GeoServer without digging through files
- web.xml tuning: managing CSRF protection and setting the Proxy Base URL
- MVT (vector tiles): optimizing vector layers for instant updates
- REST API: managing GeoServer with scripts (layer creation, styling)

## Module 4 – Acceleration & caching (MapProxy)

- MapProxy architecture: the structure of the YAML configuration
- Caching strategies: when to use the cache and when direct WMS
- Seed & cleanup: the automatic cache refresh cycle
- Security: restricting access to layers at the MapProxy level
- Performance: multi-core processing (Waitress/Gunicorn)

## Module 5 – Edge gateway & connectivity (Caddy + Cloudflare)

- Caddy Server: automatic HTTPS and reverse proxy
- Caddyfile structure: header manipulation (CSP, CORS)
- Cloudflare Tunnel (cloudflared): exposing the server to the internet without opening ports
- WAF (Web Application Firewall): blocking bots and SQL injections on Cloudflare
- Zero Trust Access: restricting access to the admin panel to team members

## Module 6 – Frontend & JS frameworks (the presentation layer)

- Stateless frontend: Leaflet / OpenLayers / MapStore integration
- Proxy authentication: how to serve protected layers to a public map
- Dynamic data rendering: WebSockets or long-polling for instant updates
- Build pipeline: containerizing a minimal frontend application

## Module 7 – Ansible: Infrastructure as Code (GIS automation)

- Inventory management: company A, company B (staging/prod)
- Roles: fedora_base, podman_setup, geoserver_deploy, caddy_config
- Secrets management: Ansible Vault for passwords and certificates
- One-click deployment: from a clean server to a ready GIS portal in 5 minutes
- Continuous configuration: updating settings on all clients at once

## Module 8 – Monitoring, logging & disaster recovery

- Netdata / Prometheus + Grafana: visual monitoring
- Uptime Kuma: service status and Telegram alerting
- Centralized logging: analysing container logs
- Backup strategy: automating pg_dump and syncing the file system (Rclone)
- Recovery drill: restoring the system from scratch from a backup

## Module 9 – Business & architecture strategy

- Pilot project design: how to start small and grow
- SLA & scalability: planning horizontal scaling (load balancing)
- Cost optimization: estimating resources for the client (CPU/RAM/storage)
- Documentation: the system passport and the user guide
