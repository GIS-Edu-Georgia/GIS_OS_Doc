# Task 27 — Final Presentation

!!! success "Task Information"
    **Phase**: 7 - Production Readiness  
    **Difficulty**: ⭐⭐⭐ Advanced  
    **Time**: 60-90 minutes of preparation + the presentation
    **Prerequisites**: Tasks 1-26 completed and understood

## 🎯 Goal

The goal of this task is to make sense of the whole project and explain it well — architecture, technologies, security, automation and DevOps principles. It is a demonstration that you not only did it, but **understand what you are doing and why**.

---

## 📋 Interview Format: the main topics

### 1. System Architecture Overview
### 2. Infrastructure & Networking
### 3. Web Stack & Database
### 4. Containerization & Orchestration
### 5. Security Implementation
### 6. Automation & Scripting
### 7. Monitoring & Logging
### 8. Backup & Disaster Recovery
### 9. DevOps Principles & Lessons Learned
### 10. Troubleshooting & Problem Solving

---

## 🏗️ 1. System Architecture Overview

### Q: "Walk me through the architecture of the whole infrastructure you built"

**Answer:**

"I built a complete, production-ready infrastructure in VirtualBox, made up of several main layers:

**Layer 1: Virtualization & OS**
- Ubuntu Server 22.04 LTS running on VirtualBox
- 2 CPU cores, 4GB RAM, 20GB disk
- full control over the infrastructure

**Layer 2: Network Layer**
- 2 network adapters: NAT (internet access) and Host-Only (SSH and management)
- static IP configuration with netplan
- UFW firewall: only ports 22, 80, 443 are open

**Layer 3: Web Server Layer**
- Nginx as the main web server and reverse proxy
- SSL/TLS encryption with a self-signed certificate
- serves static content and also proxies to the containerized applications

**Layer 4: Application Layer**
- Docker containers: web application, API, database
- orchestration with Docker Compose
- isolated networks between the containers

**Layer 5: Data Layer**
- MySQL/PostgreSQL database in a container
- persistent volumes for data storage
- Daily automated backups

**Layer 6: Automation & Monitoring**
- Bash and Python scripts for automation
- cron jobs for scheduled tasks
- log aggregation and analysis
- Resource monitoring (htop, glances)

**The architecture approach:**
The main principle was **separation of concerns** — each component does one specific job and is isolated. Nginx handles the external traffic, Docker provides application isolation, and automation makes sure the system is self-maintaining."

---

## 🌐 2. Infrastructure & Networking

### Q: "How did you configure the networking?"

**Answer:**

"I used a 2-adapter approach:

**NAT Adapter (enp0s3):**
```bash
- purpose: internet access
- through VirtualBox's NAT router
- automatic IP via DHCP
- used for: apt updates, package downloads, outbound connections
```

**Host-Only Adapter (enp0s8):**
```bash
- purpose: communication with the host machine
- Static IP: 192.168.56.10/24
- netplan configuration:
  /etc/netplan/01-netcfg.yaml
- used for: SSH access, management, development
```

**Why both?**
- NAT is needed so that the VM can install packages and connect to the internet
- Host-Only is needed so that there is a stable IP for SSH that does not change

**Verification:**
```bash
# both interfaces work
ip addr show

# Internet connectivity
ping -c 3 google.com

# Host connectivity  
ping -c 3 192.168.56.1
```"

### Q: "How did you configure the static IP?"

**Answer:**

"I used netplan, Ubuntu's standard network configuration tool.

**Configuration:**
```yaml
# /etc/netplan/01-netcfg.yaml
network:
  version: 2
  ethernets:
    enp0s3:  # NAT
      dhcp4: true
    enp0s8:  # Host-Only
      dhcp4: false
      addresses:
        - 192.168.56.10/24
```

**Why a static IP?**
1. for SSH you always know which IP to connect to
2. DNS mappings, if you set them up on the host machine
3. the IP does not change in automation scripts

**Usage:**
```bash
sudo netplan apply
sudo netplan --debug apply  # for troubleshooting
```"

---

## 🌐 3. Web Stack & Database

### Q: "Why Nginx, and how did you configure it?"

**Answer:**

"Nginx was chosen for several reasons:

**Why Nginx:**
1. **Performance** - event-driven architecture, high concurrency
2. **Resource Efficiency** - a smaller memory footprint vs Apache
3. **Reverse Proxy** - perfect for microservices architecture
4. **Modern** - the industry standard in modern web infrastructure

**How I used it:**

1. **Static Content Server:**
```nginx
server {
    listen 80;
    server_name localhost;
    root /var/www/html;
    index index.html;
    
    location / {
        try_files $uri $uri/ =404;
    }
}
```

2. **Reverse Proxy for Docker:**
```nginx
server {
    listen 80;
    server_name myapp.local;
    
    location / {
        proxy_pass http://localhost:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

3. **SSL/TLS:**
```nginx
server {
    listen 443 ssl;
    ssl_certificate /etc/nginx/ssl/nginx.crt;
    ssl_certificate_key /etc/nginx/ssl/nginx.key;
    ssl_protocols TLSv1.2 TLSv1.3;
}
```

**Benefits:**
- Single entry point for all traffic
- Load balancing capability
- SSL termination in one place
- Request logging and monitoring"

### Q: "How does the database layer work?"

**Answer:**

"I put the database in a Docker container for several reasons:

**Architecture:**
```yaml
# docker-compose.yml
services:
  db:
    image: mysql:8.0
    container_name: myapp-db
    environment:
      MYSQL_ROOT_PASSWORD: secure_root_password
      MYSQL_DATABASE: myapp_db
      MYSQL_USER: app_user
      MYSQL_PASSWORD: secure_password
    volumes:
      - db_data:/var/lib/mysql  # Persistent storage
    networks:
      - backend
    restart: unless-stopped

volumes:
  db_data:  # Named volume - data survives container restart

networks:
  backend:  # Isolated network
```

**Why a Docker container?**
1. **Isolation** - the database is not directly accessible on the host
2. **Portability** - easy migration to other servers
3. **Version Control** - specific versions via image tags
4. **Easy Backup** - backing up the volumes

**Security Practices:**
- the root password is never hardcoded
- the application user has only the privileges it needs
- the database port (3306) is not exposed on the host
- communication happens only on the backend network

**Data Persistence:**
The volume mount makes sure the data survives:
```bash
docker-compose down  # the container is removed
docker-compose up    # the data is still here!
```"

---

## 🐳 4. Containerization & Orchestration

### Q: "Why Docker, and how did you use it?"

**Answer:**

"I used Docker because it solves several fundamental problems:

**The problems Docker solves:**
1. **'Works on my machine'** - the container is identical in development and in production
2. **Dependency Hell** - every dependency is inside the container
3. **Resource Isolation** - applications do not interfere with each other
4. **Easy Scaling** - you easily run multiple instances

**What I put into containers:**

```yaml
version: '3.8'

services:
  web:
    image: nginx:alpine
    container_name: myapp-web
    ports:
      - "8080:80"
    volumes:
      - ./app:/usr/share/nginx/html:ro
    networks:
      - frontend
    depends_on:
      - api

  api:
    build: ./api
    container_name: myapp-api
    environment:
      - DB_HOST=db
      - DB_NAME=myapp_db
    networks:
      - frontend
      - backend
    depends_on:
      - db

  db:
    image: mysql:8.0
    container_name: myapp-db
    environment:
      MYSQL_DATABASE: myapp_db
      MYSQL_ROOT_PASSWORD: ${DB_ROOT_PASSWORD}
    volumes:
      - db_data:/var/lib/mysql
    networks:
      - backend

networks:
  frontend:
    driver: bridge
  backend:
    driver: bridge
    internal: true  # No external access

volumes:
  db_data:
```

**How it all works together:**

```
Internet → Nginx (Host) → Docker Container Web
                       ↓
                   API Container
                       ↓
                   DB Container
```

1. The request arrives at the host's Nginx (port 80/443)
2. The Nginx reverse proxy forwards it to the docker web container (8080)
3. The web container connects to the API container
4. The API container connects to the DB container over the backend network

**Docker commands I use:**
```bash
# build and run
docker-compose up -d --build

# Status check
docker-compose ps
docker-compose logs -f api

# Scale service
docker-compose up -d --scale api=3

# Cleanup
docker-compose down
docker system prune -a
```"

### Q: "How did you manage the Docker networks?"

**Answer:**

"I used a multi-network approach for security:

**Network Segmentation:**
```
Frontend Network:
- web container
- api container
- has internet access

Backend Network (internal: true):
- api container
- db container
- has no internet access
- internal communication only
```

**Why?**
1. **Security** - the database is isolated from external access
2. **Performance** - container-to-container communication is faster
3. **Organization** - clearly defined boundaries

**Verification:**
```bash
# check that db is only on the backend network
docker inspect myapp-db | grep NetworkMode

# Connectivity test
docker exec myapp-api ping db  # works
docker exec myapp-web ping db  # does not work (not on the backend network)
```"

---

## 🔐 5. Security Implementation

### Q: "What security measures did you use?"

**Answer:**

"Security was a multi-layered approach:

**Layer 1: Network Security - Firewall (UFW)**
```bash
# Default policy: deny all incoming
sudo ufw default deny incoming
sudo ufw default allow outgoing

# Explicit allow
sudo ufw allow 22/tcp   # SSH
sudo ufw allow 80/tcp   # HTTP
sudo ufw allow 443/tcp  # HTTPS

sudo ufw enable
```

**Why UFW?**
- a simple interface on top of iptables
- default deny philosophy - secure by default
- Easy rule management

**Layer 2: SSH Hardening**
```bash
# 1. Key-based authentication only
PubkeyAuthentication yes
PasswordAuthentication no

# 2. Root login disabled
PermitRootLogin no

# 3. Specific user access only
AllowUsers devops developer

# 4. Non-standard port (optional)
Port 2222
```

**Key Generation:**
```bash
# on the host machine
ssh-keygen -t ed25519 -C "devops@myserver"
ssh-copy-id -i ~/.ssh/id_ed25519.pub devops@192.168.56.10
```

**Layer 3: User & Permission Management**
```bash
# Principle of Least Privilege

# Developer user - sudo access
sudo adduser developer
sudo usermod -aG sudo developer

# Deploy user - no sudo
sudo adduser deploy
# for application deployment, limited permissions
```

**Layer 4: Intrusion Prevention - Fail2Ban**
```bash
# auto-blocks IPs after repeated failed logins
sudo apt install fail2ban

# SSH jail
[sshd]
enabled = true
maxretry = 3
bantime = 3600
```

**Layer 5: SSL/TLS Encryption**
```bash
# Self-signed certificate
sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout /etc/nginx/ssl/nginx.key \
  -out /etc/nginx/ssl/nginx.crt

# in production use Let's Encrypt
```

**Layer 6: Docker Security**
```bash
# 1. do not run containers as root
user: "1000:1000"

# 2. read-only volumes where possible
volumes:
  - ./app:/usr/share/nginx/html:ro

# 3. Resource limits
deploy:
  resources:
    limits:
      cpus: '0.5'
      memory: 512M

# 4. Secrets management
# never hardcode passwords in docker-compose.yml
environment:
  - DB_PASSWORD=${DB_PASSWORD}
```

**Layer 7: Regular Updates**
```bash
# Automated security updates
sudo apt install unattended-upgrades
sudo dpkg-reconfigure -plow unattended-upgrades
```

**Security Audit Checklist:**
```bash
# I check regularly:
1. sudo grep "Failed password" /var/log/auth.log
2. sudo ufw status verbose
3. sudo fail2ban-client status
4. docker ps --format "{{.Names}}: {{.Status}}"
5. sudo netstat -tulpn | grep LISTEN
```"

### Q: "How do you check that the security policies work?"

**Answer:**

```bash
# 1. Firewall Test
# Try to connect unauthorized port
telnet 192.168.56.10 3306  # should time out

# 2. SSH Test
# try a password login - it should be refused
ssh -o PasswordAuthentication=yes devops@192.168.56.10

# 3. User Permissions Test
# sudo does not work for the deploy user
su - deploy
sudo ls /root  # Permission denied

# 4. Fail2Ban Test
# Multiple failed logins - IP banned

# 5. SSL Test
openssl s_client -connect localhost:443 -tls1_2

# 6. Open Ports Scan
nmap -sV 192.168.56.10
# only 22, 80, 443 should show
```"

---

## 🤖 6. Automation & Scripting

### Q: "What automation did you build?"

**Answer:**

"I built several categories of automation:

**1. Database Backup Automation**

```bash
#!/bin/bash
# /opt/scripts/db_backup.sh

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/opt/backups/database"
DB_CONTAINER="myapp-db"
DB_NAME="myapp_db"
DB_USER="root"
DB_PASS="secure_password"

mkdir -p "$BACKUP_DIR"

# Backup creation
docker exec $DB_CONTAINER mysqldump \
  -u$DB_USER -p$DB_PASS $DB_NAME \
  > "$BACKUP_DIR/backup_$DATE.sql"

# Compression
gzip "$BACKUP_DIR/backup_$DATE.sql"

# Retention: Keep only last 7 days
find "$BACKUP_DIR" -name "*.sql.gz" -mtime +7 -delete

# Log
echo "[$DATE] Backup completed: backup_$DATE.sql.gz" >> /var/log/backup.log

# Notification (optional)
if [ $? -eq 0 ]; then
    echo "Backup success" | mail -s "DB Backup Status" admin@example.com
fi
```

**Cron Schedule:**
```bash
# Daily at 3:00 AM
0 3 * * * /opt/scripts/db_backup.sh >> /var/log/backup.log 2>&1
```

**2. Deployment Automation**

```bash
#!/bin/bash
# /opt/scripts/deploy.sh

set -e  # Exit on error

APP_DIR="/opt/myapp"
LOG_FILE="/var/log/deployment.log"

log() {
    echo "[$(date +'%Y-%m-%d %H:%M:%S')] $1" | tee -a $LOG_FILE
}

log "Starting deployment..."

# 1. Pull latest code
cd $APP_DIR
git fetch origin
git pull origin main
log "Code updated"

# 2. Build new images
docker-compose build --no-cache
log "Images built"

# 3. Stop old containers
docker-compose down
log "Old containers stopped"

# 4. Start new containers
docker-compose up -d
log "New containers started"

# 5. Health check
sleep 10
if curl -f http://localhost:8080/health; then
    log "✅ Deployment successful"
    exit 0
else
    log "❌ Health check failed - rolling back"
    git checkout HEAD~1
    docker-compose down
    docker-compose up -d
    exit 1
fi
```

**3. Log Analyzer Script**

```python
#!/usr/bin/env python3
# /opt/scripts/log_analyzer.py

import re
from collections import Counter
from datetime import datetime

LOG_FILE = "/var/log/nginx/access.log"

def analyze_logs():
    with open(LOG_FILE, 'r') as f:
        logs = f.readlines()
    
    # Parse IPs
    ips = [re.search(r'(\d+\.\d+\.\d+\.\d+)', line).group(1) 
           for line in logs if re.search(r'(\d+\.\d+\.\d+\.\d+)', line)]
    
    # Count requests per IP
    ip_counts = Counter(ips)
    
    # Find errors
    errors_404 = [line for line in logs if ' 404 ' in line]
    errors_500 = [line for line in logs if ' 500 ' in line]
    
    # Report
    print(f"📊 Log Analysis Report - {datetime.now()}")
    print(f"Total requests: {len(logs)}")
    print(f"Unique IPs: {len(ip_counts)}")
    print(f"\nTop 10 IPs:")
    for ip, count in ip_counts.most_common(10):
        print(f"  {ip}: {count} requests")
    print(f"\n404 Errors: {len(errors_404)}")
    print(f"500 Errors: {len(errors_500)}")

if __name__ == "__main__":
    analyze_logs()
```

**4. System Cleanup Automation**

```bash
#!/bin/bash
# /opt/scripts/cleanup.sh

# Remove old logs (30+ days)
find /var/log -name "*.log" -mtime +30 -delete

# Docker cleanup
docker system prune -af --volumes

# APT cleanup
sudo apt autoremove -y
sudo apt autoclean

# Temp files
rm -rf /tmp/*

echo "Cleanup completed: $(date)" >> /var/log/cleanup.log
```

**Why automation?**
1. **Consistency** - tasks are done the same way every time
2. **Reliability** - human error is minimised
3. **Time-saving** - routine tasks automatic
4. **Scalability** - scripts grow together with the infrastructure"

---

## 📊 7. Monitoring & Logging

### Q: "How do you keep track of the system's health?"

**Answer:**

"I used a multi-level monitoring approach:

**Level 1: Real-time System Monitoring**
```bash
# htop - interactive process viewer
htop
# I see: CPU, RAM, processes, load average

# glances - comprehensive monitoring
glances
# I see: CPU, RAM, disk I/O, network, processes

# Docker stats
docker stats
# I see: each container's resource usage
```

**Level 2: Log Monitoring**
```bash
# System logs
journalctl -f                    # real-time all logs
journalctl -u nginx -f           # specific service
journalctl --since "1 hour ago"  # time-based

# Nginx logs
tail -f /var/log/nginx/access.log
tail -f /var/log/nginx/error.log

# Application logs
docker-compose logs -f
docker-compose logs -f --tail=100 api
```

**Level 3: Disk Space Monitoring**
```bash
# Overall disk usage
df -h

# Directory sizes
du -sh /var/* | sort -rh | head -10

# Find large files
find / -type f -size +100M 2>/dev/null

# Automated alert
DISK_USAGE=$(df / | tail -1 | awk '{print $5}' | sed 's/%//')
if [ $DISK_USAGE -gt 80 ]; then
    echo "Disk usage critical: ${DISK_USAGE}%" | mail -s "Alert" admin@example.com
fi
```

**Level 4: Network Monitoring**
```bash
# Active connections
ss -tunap
netstat -tulpn

# Network traffic
iftop
nethogs  # per-process bandwidth

# Open ports
nmap localhost
```

**Level 5: Failed Login Attempts**
```bash
# SSH failed logins
sudo grep "Failed password" /var/log/auth.log | tail -50

# Successful sudo commands
sudo grep "sudo" /var/log/auth.log | grep "COMMAND" | tail -20

# Fail2Ban status
sudo fail2ban-client status sshd
```

**Custom Monitoring Dashboard:**
```bash
#!/bin/bash
# Simple monitoring dashboard

clear
echo "=== System Monitoring Dashboard ==="
echo ""
echo "📊 System Resources:"
echo "CPU: $(top -bn1 | grep "Cpu(s)" | awk '{print $2}')%"
echo "RAM: $(free -h | awk '/^Mem:/ {print $3 "/" $2}')"
echo "Disk: $(df -h / | awk 'NR==2 {print $3 "/" $2 " (" $5 ")"}')"
echo ""
echo "🐳 Docker Status:"
docker ps --format "{{.Names}}: {{.Status}}"
echo ""
echo "🌐 Network:"
echo "Active connections: $(ss -tun | wc -l)"
echo "Listening ports: $(ss -tuln | grep LISTEN | wc -l)"
echo ""
echo "📝 Recent Errors:"
tail -5 /var/log/nginx/error.log
```

**Why so much monitoring?**
- **Proactive** - seeing a problem before it becomes critical
- **Performance tuning** - identifying bottlenecks
- **Security** - detecting suspicious activity
- **Capacity planning** - when you will need an upgrade"

---

## 💾 8. Backup & Disaster Recovery

### Q: "How are backup and recovery done?"

**Answer:**

"The backup strategy is a 3-level approach:

**Level 1: Database Backup**

```bash
# Automated daily backup
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
DB_NAME="myapp_db"

# 1. Create backup
docker exec myapp-db mysqldump -uroot -p$DB_PASS $DB_NAME \
  > /opt/backups/db/backup_$DATE.sql

# 2. Compress
gzip /opt/backups/db/backup_$DATE.sql

# 3. Upload to remote (optional)
scp /opt/backups/db/backup_$DATE.sql.gz \
  backup-server:/backups/

# 4. Keep only 7 days locally
find /opt/backups/db -name "*.sql.gz" -mtime +7 -delete
```

**Cron Schedule:**
```
0 3 * * * /opt/scripts/db_backup.sh
```

**Level 2: Application & Config Backup**

```bash
#!/bin/bash
# Full application backup

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/opt/backups/full"

mkdir -p $BACKUP_DIR

# Backup includes:
tar -czf $BACKUP_DIR/full_backup_$DATE.tar.gz \
  /opt/myapp \                     # Application code
  /etc/nginx \                     # Nginx configs
  /etc/systemd/system/*.service \  # Custom services
  /opt/scripts \                   # Automation scripts
  /home/devops/.ssh \              # SSH keys
  /opt/backups/db/backup_latest.sql.gz  # Latest DB backup

# Metadata file
echo "Backup created: $DATE" > $BACKUP_DIR/backup_$DATE.meta
echo "Hostname: $(hostname)" >> $BACKUP_DIR/backup_$DATE.meta
echo "System: $(lsb_release -d | cut -f2)" >> $BACKUP_DIR/backup_$DATE.meta
```

**Level 3: VM Snapshot (VirtualBox)**

```bash
# VirtualBox CLI commands
VBoxManage snapshot "Ubuntu-DevOps-Server" take "backup_$(date +%Y%m%d)" \
  --description "Automated snapshot"

# List snapshots
VBoxManage snapshot "Ubuntu-DevOps-Server" list

# Keep only last 3 snapshots
# (cleanup script needed)
```

---

**Disaster Recovery Procedure:**

### Scenario 1: Database Corruption

```bash
# 1. Stop application
docker-compose down

# 2. Remove corrupted database
docker volume rm myapp_db_data

# 3. Restore from backup
gunzip /opt/backups/db/backup_20240211_030000.sql.gz
docker-compose up -d db
sleep 10
docker exec -i myapp-db mysql -uroot -p$DB_PASS $DB_NAME \
  < /opt/backups/db/backup_20240211_030000.sql

# 4. Restart application
docker-compose up -d
```

**Recovery Time: ~5 minutes**

### Scenario 2: Full Server Failure

```bash
# on the NEW VM:

# 1. Install base system
# - Ubuntu Server 22.04
# - Docker & Docker Compose
# - Basic tools

# 2. Transfer backup
scp backup-server:/backups/full_backup_20240211.tar.gz .

# 3. Extract
tar -xzf full_backup_20240211.tar.gz -C /

# 4. Restore database
# (the same steps as in Scenario 1)

# 5. Start services
docker-compose up -d
sudo systemctl restart nginx

# 6. Verify
curl http://localhost
docker-compose ps
```

**Recovery Time: ~30 minutes**

### Scenario 3: Accidental File Deletion

```bash
# if a critical file was deleted

# 1. Check if in Git
cd /opt/myapp
git status
git checkout -- deleted_file.conf

# 2. if it is not in Git, from the backup
tar -xzf /opt/backups/full_backup_latest.tar.gz \
  --strip-components=2 \
  opt/myapp/deleted_file.conf
```

**Recovery Time: ~2 minutes**

---

**Backup Testing:**

```bash
# I test recovery regularly (monthly):

#!/bin/bash
# Test restoration on separate VM

echo "Testing backup restoration..."

# 1. Create test environment
VBoxManage clonevm "Ubuntu-DevOps-Server" \
  --name "Recovery-Test" \
  --register

# 2. Start test VM
VBoxManage startvm "Recovery-Test" --type headless

# 3. Run recovery procedure
# ... restoration commands ...

# 4. Verify
curl http://test-vm-ip/health

# 5. Cleanup
VBoxManage controlvm "Recovery-Test" poweroff
VBoxManage unregistervm "Recovery-Test" --delete

if [ $? -eq 0 ]; then
    echo "✅ Backup recovery test: PASSED"
else
    echo "❌ Backup recovery test: FAILED"
fi
```

**Backup Strategy Summary:**
- **3-2-1 Rule**: 3 copies, 2 different media, 1 offsite
- **Automated**: daily backups without human intervention
- **Tested**: Monthly recovery drills
- **Documented**: Clear recovery procedures
- **Monitored**: Backup success/failure alerts"

---

## 🎓 9. DevOps Principles & Lessons Learned

### Q: "What did you learn about DevOps from this project?"

**Answer:**

"This project taught me DevOps's fundamental principles:

**1. Infrastructure as Code (IaC)**

Before I knew DevOps, I did everything manually. Now:

```bash
# everything is in code:
- Docker Compose files
- Nginx configs
- Netplan network configs
- Automation scripts
```

**Why it matters:**
- **Reproducibility** - the same environment everywhere
- **Version Control** - every change in Git
- **Documentation** - the code itself is documentation
- **Collaboration** - working as a team

**2. Automation First**

"If you do it twice, automate it the third time"

```bash
# Before DevOps:
- Manually backup database
- Manually deploy changes
- Manually check logs

# After DevOps:
- Cron job backups
- Deployment script
- Log aggregation
```

**3. Continuous Integration / Continuous Deployment**

I realised that deployment should not be a scary event:

```bash
# Old way: big deployments, because it is hard
Friday 11PM: "Let's deploy everything we coded this month"
          ↓
        DISASTER

# DevOps way: Small frequent deployments
Every day: "Let's deploy this small change"
          ↓
       Less risk, faster feedback
```

**4. Monitoring & Observability**

"You can't fix what you can't see"

- **Before**: a problem when users complain
- **After**: I see a problem before it reaches the users

```bash
# Proactive monitoring:
- CPU/RAM usage trends
- Disk space alerts
- Error rate monitoring
- Security audit logs
```

**5. Security in Depth**

Not "set and forget" - but layers:

```
Level 1: Firewall
Level 2: SSH hardening
Level 3: Fail2Ban
Level 4: Docker isolation
Level 5: SSL/TLS
Level 6: Regular updates
Level 7: Security audits
```

**6. Documentation**

Code matters, but documentation matters even more:

```markdown
# Good documentation includes:
1. What is this?
2. Why is it done this way?
3. How do I use it?
4. What problems might you run into?
5. How to troubleshoot?
```

**7. Fail Fast, Learn Faster**

How many times it broke on me:

```bash
# Break 1: SSH locked out
Lesson: Always test firewall rules with second session open

# Break 2: Database corrupted
Lesson: Test backups, not just create them

# Break 3: Out of disk space
Lesson: Monitor disk usage proactively

# Break 4: Docker port conflicts
Lesson: Document all port mappings

# Break 5: Nginx config syntax error
Lesson: Always test config before reload: nginx -t
```

Every failure taught me something new.

**8. DevOps Culture - Not Just Tools**

DevOps is not just Docker and Kubernetes:

```
DevOps = Culture + Automation + Measurement + Sharing

Culture: Collaboration, ownership, learning
Automation: Scripts, CI/CD, IaC
Measurement: Metrics, monitoring, feedback
Sharing: Documentation, knowledge transfer
```

**Key Takeaways:**

✅ **Automate Repetitive Tasks** - save time, reduce mistakes
✅ **Infrastructure as Code** - reproducible environments  
✅ **Security is Not Optional** - multiple layers  
✅ **Monitor Everything** - proactive > reactive  
✅ **Document As You Go** - future you will thank you  
✅ **Test Your Backups** - untested backup = no backup  
✅ **Keep Learning** - technology changes fast  

**Real-world Applications:**

I realised that DevOps skills are useful:
1. In startups: you run the whole infrastructure
2. In the enterprise: automation and efficiency
3. Personal projects: professional deployment
4. Career: for DevOps engineer roles

**Most Important Lesson:**

> "Perfect is not your goal. Working and maintainable is the goal.
> Start simple, automate gradually, document everything, test regularly."

---

## 🔧 10. Troubleshooting & Problem Solving

### Q: "What problems did you run into, and how did you solve them?"

**Answer:**

"Here are the real problems I ran into:

### Problem 1: SSH Connection Refused

**Symptom:**
```bash
ssh devops@192.168.56.10
ssh: connect to host 192.168.56.10 port 22: Connection refused
```

**Diagnosis:**
```bash
# on the VM (VirtualBox console):
sudo systemctl status sshd  # Running
sudo ufw status            # Port 22 blocked!
```

**Solution:**
```bash
sudo ufw allow 22/tcp
sudo ufw reload
```

**Lesson:** always allow the SSH port in the firewall before you enable it!

---

### Problem 2: Docker Container Won't Start

**Symptom:**
```bash
docker-compose up -d
Error: port 3306 already in use
```

**Diagnosis:**
```bash
# what is using port 3306?
sudo netstat -tulpn | grep 3306
# Output: mysql service (host OS)
```

**Solution:**
```bash
# stop the host's MySQL (because we want it in the container)
sudo systemctl stop mysql
sudo systemctl disable mysql

docker-compose up -d
```

**Lesson:** check for port conflicts before you start the containers

---

### Problem 3: Nginx 502 Bad Gateway

**Symptom:**
```bash
curl http://localhost
502 Bad Gateway
```

**Diagnosis:**
```bash
# Check nginx error log
sudo tail /var/log/nginx/error.log
# Output: "connect() failed (111: Connection refused) 
# while connecting to upstream"

# the backend is not running?
docker ps
# myapp-api: Restarting (1) 5 seconds ago
```

**Solution:**
```bash
# Check application logs
docker logs myapp-api
# Output: Database connection failed

# the database was down
docker-compose restart db
docker-compose restart api
```

**Lesson:** 502 errors = backend problem, check upstream services

---

### Problem 4: Disk Full

**Symptom:**
```bash
docker-compose build
Error: no space left on device
```

**Diagnosis:**
```bash
df -h
# /dev/sda1  20G  20G  0  100% /

# what is taking the space?
du -sh /* | sort -rh | head -5
# /var: 15G (docker images and logs!)
```

**Solution:**
```bash
# Docker cleanup
docker system prune -a --volumes
# Freed: 10GB!

# Setup log rotation
sudo vim /etc/logrotate.d/nginx
# rotate logs weekly, keep only 4 weeks

# Setup automated cleanup
# (cleanup.sh script)
```

**Lesson:** Monitor disk space, automate cleanup, log rotation

---

### Problem 5: Slow Database Queries

**Symptom:**
```bash
# the website loads very slowly
```

**Diagnosis:**
```bash
# Check container resources
docker stats
# myapp-db: CPU: 95%, RAM: 90%

# it is at the maximum of its resource limits
```

**Solution:**
```yaml
# docker-compose.yml
services:
  db:
    deploy:
      resources:
        limits:
          memory: 1G  # raised from 512M
          cpus: '1.0'  # raised from 0.5
```

```bash
docker-compose up -d --force-recreate
```

**Lesson:** Monitor resource usage, adjust limits accordingly

---

### Problem 6: Git Merge Conflicts

**Symptom:**
```bash
git pull origin main
CONFLICT (content): Merge conflict in docker-compose.yml
```

**Solution:**
```bash
# 1. Check what changed
git diff

# 2. Edit conflicted file
vim docker-compose.yml
# Resolve <<<<<<, ======, >>>>>> markers

# 3. Mark as resolved
git add docker-compose.yml
git commit -m "Resolve merge conflict"
```

**Lesson:** Regular small commits > rare large commits

---

### Troubleshooting Methodology:

```
1. Identify symptoms
   - What is not working?
   - error messages?
   
2. Gather information
   - logs (system, application, container)
   - resource usage (CPU, RAM, disk)
   - network connectivity
   
3. Isolate the problem
   - which layer? (network, web, app, db)
   - which component?
   
4. Form hypothesis
   - What could the cause be?
   
5. Test hypothesis
   - reproducible?
   - does fix work?
   
6. Document solution
   - README, wiki, or comments
   - help future you!
```

**Essential Troubleshooting Commands:**

```bash
# System level
systemctl status <service>
journalctl -u <service> -f
dmesg | tail

# Network
ping, curl, telnet
ss -tulpn
netstat -tulpn

# Docker
docker ps -a
docker logs <container>
docker inspect <container>
docker stats

# Disk
df -h
du -sh /*
lsof | grep deleted

# Process
ps aux | grep <name>
htop
kill -9 <pid>
```"

---

## 🎤 Interview Preparation Tips

### How to prepare for the presentation:

**1. Go through the project from start to finish:**
```bash
# write down notes:
1. what you did in each phase
2. what problems you ran into
3. how you solved them
4. what you learned
```

**2. Getting the demo environment ready:**
```bash
# make sure everything works:
- the VM is on
- Services running
- the backups work
- Logs accessible
```

**3. Prepare for the questions:**

**Common Interview Questions:**

1. "Why Docker and not a direct installation?"
2. "How would you scale this infrastructure?"
3. "What would you do in a production environment?"
4. "How would you handle high traffic?"
5. "Which metrics would you monitor?"

**4. Use the STAR method:**

```
Situation: what the problem/situation was
Task: what had to be done
Action: what steps you took
Result: what the result was
```

**Example:**

Q: "Tell me about a challenge you faced"

A: 
```
Situation: the Docker containers could not connect to the database
Task: I needed to get the communication between the containers working
Action: 
  1. I checked the Docker network configuration
  2. I created a dedicated backend network
  3. I added network aliases to the database container
  4. I updated the environment variables in the API container
Result: the containers connected successfully, and the application worked fully
```

**5. Portfolio Presentation:**

```markdown
# GitHub Repository Showcase:
1. Clean code structure
2. Comprehensive README
3. Documentation (MkDocs)
4. Working demos (screenshots/GIFs)
5. Scripts with comments
```

---

## ✅ Final Checklist

Check that you are ready for the presentation:

### Technical Knowledge:
- [ ] you understand the whole architecture top to bottom
- [ ] you remember every major configuration
- [ ] you know the troubleshooting methodology
- [ ] you can explain the DevOps principles

### Demo Readiness:
- [ ] the VM is on and functional
- [ ] every service works
- [ ] a backup/restore test has been done
- [ ] the monitoring dashboards are available

### Documentation:
- [ ] the README is complete
- [ ] the scripts are well commented
- [ ] the MkDocs documentation is deployed
- [ ] screenshots/diagrams are ready

### Soft Skills:
- [ ] you can give a clear explanation
- [ ] you are ready for questions
- [ ] confident but humble
- [ ] enthusiastic about your work

---

## 🎯 The result

After completing Task 27 you should be able to:

✅ **explain the full architecture**, from the VM to the containers
✅ **demonstrate a working system** in real time
✅ **discuss the security measures** and why they matter
✅ **explain the backup strategy** and the recovery procedures
✅ **articulate the DevOps principles** and what you learned
✅ **answer questions** with confidence
✅ **showcase technical skills** for your portfolio

---

## 🚀 Next steps

**Short-term:**
1. Practise the presentation 2-3 times
2. Record yourself - improve your delivery
3. Prepare 5-10 minute version (elevator pitch)
4. Prepare 30-60 minute detailed version

**Long-term:**
1. Deploy a real application in production
2. Learn Kubernetes (the next step after Docker)
3. Implement CI/CD pipeline (GitHub Actions, Jenkins)
4. Learn cloud platforms (AWS, Azure, GCP)
5. Contribute open source DevOps projects

---

## 📚 Additional resources

**Books:**
- "The Phoenix Project" - Gene Kim
- "The DevOps Handbook" - Gene Kim et al.
- "Site Reliability Engineering" - Google

**Online Courses:**
- KodeKloud - DevOps
- A Cloud Guru - DevOps Path
- Pluralsight - DevOps Path

**Communities:**
- r/devops
- DevOps.com
- CNCF Slack

---

## 🎊 Congratulations!

You have gone through 27 tasks and built a complete, production-ready infrastructure!

**This is only the beginning. DevOps is a journey, not a destination.**

**Happy DevOps-ing! 🚀**