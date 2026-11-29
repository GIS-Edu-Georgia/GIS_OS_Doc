# Task 15 — Containerized Application

## Architecture
```mermaid
flowchart TD
    subgraph HOST["🖥️ Host Machine"]
        P1["Port 8080"]
        P2["Port 8081"]
    end

    subgraph DOCKER["🐳 Docker Network — docker-app_default"]
        subgraph WEB["web — Nginx"]
            W1["📄 Static Files — index.html"]
            W2["🔀 Reverse Proxy — /adminer/"]
        end

        subgraph DB["db — PostgreSQL 16"]
            D1["🗄️ app_db"]
            D2["👤 appuser"]
            D3["💚 Healthcheck — pg_isready"]
        end

        subgraph ADM["adminer — DB Panel"]
            A1["🌐 Web UI :8080"]
        end
    end

    subgraph VOL["💾 Persistent Storage"]
        V1["pgdata volume"]
    end

    P1 -->|":8080 → :80"| WEB
    P2 -->|":8081 → :8080"| ADM
    W2 -->|"proxy_pass"| A1
    A1 -->|"SQL"| D1
    DB --- V1

```

## The project structure:

```bash
mkdir -p ~/docker-app/nginx
cd ~/docker-app
```

### The final structure looks like this:

```
docker-app/
├── docker-compose.yml        # description of the services 
└── nginx/
    ├── nginx.conf            # Nginx configuration
    └── index.html            # the web page
```

## The Docker Compose configuration

This is the main file: it describes all three services and sets up the connections between them.


```bash
nano ~/docker-app/docker-compose.yml
```

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./nginx/index.html:/usr/share/nginx/html/index.html:ro
      - ./nginx/nginx.conf:/etc/nginx/conf.d/default.conf:ro
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: app_db
      POSTGRES_USER: appuser
      POSTGRES_PASSWORD: change_me_lab_password
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U appuser -d app_db"]
      interval: 5s
      timeout: 3s
      retries: 5
    restart: unless-stopped

  adminer:
    image: adminer:latest
    ports:
      - "8081:8080"
    depends_on:
      - db
    restart: unless-stopped

volumes:
  pgdata:
```

## Explaining the services

### The Nginx web server configuration


| Parameter | Meaning |
|-----------|-------------|
| `image: nginx:alpine` | a lightweight Nginx image (~40MB, on Alpine Linux) |
| `ports: "8080:80"` | connects the host's port 8080 to the container's port 80 |
| `volumes: ...index.html:ro` | mounts a local file into the container (read-only) |
| `depends_on: db: condition: service_healthy` | waits until the DB passes its healthcheck |
| `restart: unless-stopped` | restarts automatically after a crash |


#### `db` — PostgreSQL Database

| Parameter | Meaning |
|-----------|-------------|
| `image: postgres:16-alpine` | PostgreSQL 16 on Alpine |
| `environment` | the database name, user, password |
| `volumes: pgdata:/var/lib/...` | a named volume — the data survives even after the container is deleted |
| `healthcheck` | checks readiness with the `pg_isready` command every 5 seconds |

#### `adminer` — Database Management UI

| Parameter | Meaning |
|-----------|-------------|
| `image: adminer:latest` | a web interface for managing the DB |
| `ports: "8081:8080"` | the host's 8081 → the container's 8080 |
| `depends_on: db` | starts after the DB (without the healthcheck) |

#### `volumes: pgdata`

The named volume makes sure that PostgreSQL's data is not lost after `docker compose down`. The data is deleted only with `docker volume rm`.

---

```bash
nano ~/docker-app/nginx/nginx.conf
```

```nginx
server {
    listen 80;
    server_name localhost;

    location / {
        root /usr/share/nginx/html;
        index index.html;
    }

    location /adminer/ {
        proxy_pass http://adminer:8080/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Location
What each `location` block does:

- **`/`** — the main page, from our `index.html` file
- **`/adminer/`** — forwards the request to the Adminer container. Thanks to Docker's internal DNS, the name `adminer` resolves automatically to the right IP

> 💡 The `proxy_set_header` headers are essential, so that Adminer knows the client's real IP address and hostname.


## The web page 

### Database status

```bash
nano ~/docker-app/nginx/index.html
```

```html
<!DOCTYPE html>
<html lang="ka">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Docker App</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', sans-serif;
            background: #0f172a;
            color: #e2e8f0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .card {
            background: #1e293b;
            border-radius: 16px;
            padding: 2.5rem;
            max-width: 500px;
            width: 90%;
            box-shadow: 0 20px 60px rgba(0,0,0,0.5);
            text-align: center;
        }
        h1 { font-size: 1.8rem; margin-bottom: 0.5rem; }
        .emoji { font-size: 3rem; margin-bottom: 1rem; }
        .services {
            margin: 1.5rem 0;
            text-align: left;
        }
        .service {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.8rem 1rem;
            margin: 0.5rem 0;
            background: #0f172a;
            border-radius: 10px;
        }
        .dot {
            width: 12px; height: 12px;
            background: #22c55e;
            border-radius: 50%;
            box-shadow: 0 0 8px rgba(34,197,94,0.5);
        }
        .btn {
            display: inline-block;
            margin-top: 1.5rem;
            padding: 0.7rem 1.5rem;
            background: #3b82f6;
            color: #fff;
            text-decoration: none;
            border-radius: 10px;
            font-weight: 600;
            transition: background 0.2s;
        }
        .btn:hover { background: #2563eb; }
        .footer { margin-top: 1.5rem; font-size: 0.8rem; color: #64748b; }
    </style>
</head>
<body>
    <div class="card">
        <div class="emoji">🐳</div>
        <h1>Docker App Running!</h1>
        <p>Nginx + PostgreSQL + Adminer</p>

        <div class="services">
            <div class="service">
                <div class="dot"></div>
                <span><strong>Nginx</strong> — Web Server (port 8080)</span>
            </div>
            <div class="service">
                <div class="dot"></div>
                <span><strong>PostgreSQL 16</strong> — Database</span>
            </div>
            <div class="service">
                <div class="dot"></div>
                <span><strong>Adminer</strong> — DB Management</span>
            </div>
        </div>

        <a href="/adminer/" class="btn">Open Adminer (DB Panel)</a>

        <div class="footer">
            Task 15 — Containerized Application ✅
        </div>
    </div>
</body>
</html>

```

## Starting the application

```bash
cd ~/docker-app
docker compose up -d
```


The `-d` flag (detached) runs the services in the background.

```console
k@devserver:~$ mkdir -p ~/docker-app/nginx
k@devserver:~$ cd ~/docker-app
k@devserver:~/docker-app$ nano ~/docker-app/docker-compose.yml
k@devserver:~/docker-app$ nano ~/docker-app/nginx/nginx.conf
k@devserver:~/docker-app$ nano ~/docker-app/nginx/index.html
k@devserver:~/docker-app$ cd ~/docker-app
k@devserver:~/docker-app$ docker compose up -d
[+] up 46/47
 ✔ Image adminer:latest           Pulled                                                                                                                                                           93.2ss
 ✔ Image postgres:16-alpine       Pulled                                                                                                                                                           134.1s
 ✔ Image nginx:alpine             Pulled                                                                                                                                                           78.5ss
 ✔ Network docker-app_default     Created                                                                                                                                                          0.4s
 ✔ Volume docker-app_pgdata       Created                                                                                                                                                          0.0s
 ✔ Container docker-app-db-1      Healthy                                                                                                                                                          16.7s
 ✔ Container docker-app-adminer-1 Created                                                                                                                                                          1.7s
 ✔ Container docker-app-web-1     Created                                                                                                                                                          1.7s
k@devserver:~/docker-app$
```


## Checking the status
```bash
docker compose ps
```

```console
k@devserver:~/docker-app$ docker compose ps
NAME                   IMAGE                COMMAND                  SERVICE   CREATED         STATUS                   PORTS
docker-app-adminer-1   adminer:latest       "entrypoint.sh docke…"   adminer   4 minutes ago   Up 4 minutes             0.0.0.0:8081->8080/tcp, [::]:8081->8080/tcp
docker-app-db-1        postgres:16-alpine   "docker-entrypoint.s…"   db        4 minutes ago   Up 4 minutes (healthy)   5432/tcp
docker-app-web-1       nginx:alpine         "/docker-entrypoint.…"   web       4 minutes ago   Up 3 minutes             0.0.0.0:8080->80/tcp, [::]:8080->80/tcp
k@devserver:~/docker-app$
```

> ✅ All three services are `Up`, and PostgreSQL shows `(healthy)` — the healthcheck passed.



## Access from the browser

| What | Address |
|----|-----------|
| The web page | `http://192.168.56.101:8080` |
| Adminer (directly) | `http://192.168.56.101:8081` |
| Adminer (through the Nginx proxy) | `http://192.168.56.101:8080/adminer/` |


### Logging in to Adminer

Enter the following in Adminer's form:

| Field | Value |
|------|-------------|
| System | PostgreSQL |
| Server | `db` |
| Username | `appuser` |
| Password | `change_me_lab_password` |
| Database | `app_db` |

> 💡 In the Server field we write `db`, not an IP — inside the Docker Compose network the services find each other by name.



## Frequently used commands

```bash
# start the services (in the background)
docker compose up -d
```
```bash
# view the status
docker compose ps
```
```bash
# view the logs (of all services)
docker compose logs
```
```bash
# the logs of one service (real-time)
docker compose logs -f db
```
```bash
# stop the services (removes the containers, the volume stays)
docker compose down
```
```bash
# stop the services + delete the volumes (the data is lost!)
docker compose down -v
```

```console
k@devserver:~/docker-app$ docker compose logs
web-1  | /docker-entrypoint.sh: /docker-entrypoint.d/ is not empty, will attempt to perform configuration
adminer-1  | [Tue Feb 10 19:11:29 2026] PHP 8.4.17 Development Server (http://[::]:8080) started
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48620 Accepted
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48620 [200]: GET /
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48620 Closing
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48634 Accepted
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48634 [200]: GET /?file=default.css&version=5.4.2
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48634 Closing
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48636 Accepted
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48636 [200]: GET /?file=functions.js&version=5.4.2
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48636 Closing
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48656 Accepted
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48646 Accepted
web-1      | /docker-entrypoint.sh: Looking for shell scripts in /docker-entrypoint.d/
web-1      | /docker-entrypoint.sh: Launching /docker-entrypoint.d/10-listen-on-ipv6-by-default.sh
web-1      | 10-listen-on-ipv6-by-default.sh: info: can not modify /etc/nginx/conf.d/default.conf (read-only file system?)
web-1      | /docker-entrypoint.sh: Sourcing /docker-entrypoint.d/15-local-resolvers.envsh
web-1      | /docker-entrypoint.sh: Launching /docker-entrypoint.d/20-envsubst-on-templates.sh
web-1      | /docker-entrypoint.sh: Launching /docker-entrypoint.d/30-tune-worker-processes.sh
web-1      | /docker-entrypoint.sh: Configuration complete; ready for start up
web-1      | 2026/02/10 19:11:40 [notice] 1#1: using the "epoll" event method
web-1      | 2026/02/10 19:11:40 [notice] 1#1: nginx/1.29.5
web-1      | 2026/02/10 19:11:40 [notice] 1#1: built by gcc 15.2.0 (Alpine 15.2.0)
web-1      | 2026/02/10 19:11:40 [notice] 1#1: OS: Linux 6.8.0-100-generic
web-1      | 2026/02/10 19:11:40 [notice] 1#1: getrlimit(RLIMIT_NOFILE): 1024:524288
web-1      | 2026/02/10 19:11:40 [notice] 1#1: start worker processes
web-1      | 2026/02/10 19:11:40 [notice] 1#1: start worker process 21
web-1      | 2026/02/10 19:11:40 [notice] 1#1: start worker process 22
web-1      | 2026/02/10 19:11:40 [notice] 1#1: start worker process 23
web-1      | 2026/02/10 19:11:40 [notice] 1#1: start worker process 24
web-1      | 192.168.56.1 - - [10/Feb/2026:19:17:06 +0000] "GET / HTTP/1.1" 200 2758 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36" "-"
web-1      | 192.168.56.1 - - [10/Feb/2026:19:17:07 +0000] "GET /favicon.ico HTTP/1.1" 404 555 "http://192.168.56.101:8080/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36" "-"
web-1      | 2026/02/10 19:17:07 [error] 21#21: *1 open() "/usr/share/nginx/html/favicon.ico" failed (2: No such file or directory), client: 192.168.56.1, server: localhost, request: "GET /favicon.ico HTTP/1.1", host: "192.168.56.101:8080", referrer: "http://192.168.56.101:8080/"
db-1       | The files belonging to this database system will be owned by user "postgres".
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48656 [200]: GET /?file=dark.css&version=5.4.2
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48656 Closing
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48646 [200]: GET /?file=logo.png&version=5.4.2
adminer-1  | [Tue Feb 10 19:17:15 2026] [::ffff:172.18.0.4]:48646 Closing
adminer-1  | [Tue Feb 10 19:18:05 2026] [::ffff:192.168.56.1]:64530 Accepted
adminer-1  | [Tue Feb 10 19:18:05 2026] [::ffff:192.168.56.1]:64530 [200]: GET /
adminer-1  | [Tue Feb 10 19:18:05 2026] [::ffff:192.168.56.1]:64530 Closing
adminer-1  | [Tue Feb 10 19:18:05 2026] [::ffff:192.168.56.1]:58510 Accepted
adminer-1  | [Tue Feb 10 19:18:05 2026] [::ffff:192.168.56.1]:52270 Accepted
adminer-1  | [Tue Feb 10 19:18:05 2026] [::ffff:192.168.56.1]:58510 [200]: GET /?file=default.css&version=5.4.2
adminer-1  | [Tue Feb 10 19:18:05 2026] [::ffff:192.168.56.1]:58510 Closing
adminer-1  | [Tue Feb 10 19:18:05 2026] [::ffff:192.168.56.1]:52270 [200]: GET /?file=functions.js&version=5.4.2
adminer-1  | [Tue Feb 10 19:18:05 2026] [::ffff:192.168.56.1]:52270 Closing
adminer-1  | [Tue Feb 10 19:18:06 2026] [::ffff:192.168.56.1]:50365 Accepted
adminer-1  | [Tue Feb 10 19:18:06 2026] [::ffff:192.168.56.1]:50365 [200]: GET /?file=logo.png&version=5.4.2
adminer-1  | [Tue Feb 10 19:18:06 2026] [::ffff:192.168.56.1]:50365 Closing
adminer-1  | [Tue Feb 10 19:18:06 2026] [::ffff:192.168.56.1]:59937 Accepted
adminer-1  | [Tue Feb 10 19:18:06 2026] [::ffff:192.168.56.1]:59937 [200]: GET /?file=dark.css&version=5.4.2
adminer-1  | [Tue Feb 10 19:18:06 2026] [::ffff:192.168.56.1]:59937 Closing
adminer-1  | [Tue Feb 10 19:18:40 2026] [::ffff:192.168.56.1]:60589 Accepted
adminer-1  | [Tue Feb 10 19:18:40 2026] [::ffff:192.168.56.1]:60589 [302]: POST /
adminer-1  | [Tue Feb 10 19:18:40 2026] [::ffff:192.168.56.1]:60589 Closing
adminer-1  | [Tue Feb 10 19:18:40 2026] [::ffff:192.168.56.1]:55250 Accepted
adminer-1  | [Tue Feb 10 19:18:40 2026] [::ffff:192.168.56.1]:55250 [403]: GET /?server=db&username=appuser&db=app_db
adminer-1  | [Tue Feb 10 19:18:40 2026] [::ffff:192.168.56.1]:55250 Closing
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:58682 Accepted
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:58682 [302]: POST /?server=db&username=appuser&db=app_db
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:58682 Closing
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:58589 Accepted
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:58589 [302]: GET /?pgsql=db&username=appuser&db=app_db
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:58589 Closing
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:63223 Accepted
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:63223 [200]: GET /?pgsql=db&username=appuser&db=app_db&ns=public
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:63223 Closing
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:65136 Accepted
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:65136 [200]: GET /?file=jush.js&version=5.4.2
adminer-1  | [Tue Feb 10 19:18:51 2026] [::ffff:192.168.56.1]:65136 Closing
web-1      | 192.168.56.1 - - [10/Feb/2026:19:17:15 +0000] "GET /adminer/ HTTP/1.1" 200 2319 "http://192.168.56.101:8080/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36" "-"
web-1      | 192.168.56.1 - - [10/Feb/2026:19:17:15 +0000] "GET /adminer/?file=default.css&version=5.4.2 HTTP/1.1" 200 3040 "http://192.168.56.101:8080/adminer/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36" "-"
web-1      | 192.168.56.1 - - [10/Feb/2026:19:17:15 +0000] "GET /adminer/?file=functions.js&version=5.4.2 HTTP/1.1" 200 8710 "http://192.168.56.101:8080/adminer/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36" "-"
web-1      | 192.168.56.1 - - [10/Feb/2026:19:17:15 +0000] "GET /adminer/?file=logo.png&version=5.4.2 HTTP/1.1" 200 622 "http://192.168.56.101:8080/adminer/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36" "-"
web-1      | 192.168.56.1 - - [10/Feb/2026:19:17:15 +0000] "GET /adminer/?file=dark.css&version=5.4.2 HTTP/1.1" 200 769 "http://192.168.56.101:8080/adminer/" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36" "-"
db-1       | This user must also own the server process.
db-1       |
db-1       | The database cluster will be initialized with locale "en_US.utf8".
db-1       | The default database encoding has accordingly been set to "UTF8".
db-1       | The default text search configuration will be set to "english".
db-1       |
db-1       | Data page checksums are disabled.
db-1       |
db-1       | fixing permissions on existing directory /var/lib/postgresql/data ... ok
db-1       | creating subdirectories ... ok
db-1       | selecting dynamic shared memory implementation ... posix
db-1       | selecting default max_connections ... 100
db-1       | selecting default shared_buffers ... 128MB
db-1       | selecting default time zone ... UTC
db-1       | creating configuration files ... ok
db-1       | running bootstrap script ... ok
db-1       | sh: locale: not found
db-1       | 2026-02-10 19:11:31.906 UTC [36] WARNING:  no usable system locales were found
db-1       | performing post-bootstrap initialization ... ok
db-1       | initdb: warning: enabling "trust" authentication for local connections
db-1       | initdb: hint: You can change this by editing pg_hba.conf or using the option -A, or --auth-local and --auth-host, the next time you run initdb.
db-1       | syncing data to disk ... ok
db-1       |
db-1       |
db-1       | Success. You can now start the database server using:
db-1       |
db-1       |     pg_ctl -D /var/lib/postgresql/data -l logfile start
db-1       |
db-1       | waiting for server to start....2026-02-10 19:11:36.629 UTC [48] LOG:  starting PostgreSQL 16.11 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
db-1       | 2026-02-10 19:11:36.648 UTC [48] LOG:  listening on Unix socket "/var/run/postgresql/.s.PGSQL.5432"
db-1       | 2026-02-10 19:11:36.685 UTC [51] LOG:  database system was shut down at 2026-02-10 19:11:34 UTC
db-1       | 2026-02-10 19:11:36.725 UTC [48] LOG:  database system is ready to accept connections
db-1       |  done
db-1       | server started
db-1       | CREATE DATABASE
db-1       |
db-1       |
db-1       | /usr/local/bin/docker-entrypoint.sh: ignoring /docker-entrypoint-initdb.d/*
db-1       |
db-1       | waiting for server to shut down....2026-02-10 19:11:37.164 UTC [48] LOG:  received fast shutdown request
db-1       | 2026-02-10 19:11:37.194 UTC [48] LOG:  aborting any active transactions
db-1       | 2026-02-10 19:11:37.206 UTC [48] LOG:  background worker "logical replication launcher" (PID 54) exited with exit code 1
db-1       | 2026-02-10 19:11:37.224 UTC [49] LOG:  shutting down
db-1       | 2026-02-10 19:11:37.249 UTC [49] LOG:  checkpoint starting: shutdown immediate
db-1       | 2026-02-10 19:11:38.116 UTC [49] LOG:  checkpoint complete: wrote 926 buffers (5.7%); 0 WAL file(s) added, 0 removed, 0 recycled; write=0.153 s, sync=0.656 s, total=0.891 s; sync files=301, longest=0.025 s, average=0.003 s; distance=4272 kB, estimate=4272 kB; lsn=0/191E918, redo lsn=0/191E918
db-1       | 2026-02-10 19:11:38.137 UTC [48] LOG:  database system is shut down
db-1       |  done
db-1       | server stopped
db-1       |
db-1       | PostgreSQL init process complete; ready for start up.
db-1       |
db-1       | 2026-02-10 19:11:38.274 UTC [1] LOG:  starting PostgreSQL 16.11 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
db-1       | 2026-02-10 19:11:38.279 UTC [1] LOG:  listening on IPv4 address "0.0.0.0", port 5432
db-1       | 2026-02-10 19:11:38.280 UTC [1] LOG:  listening on IPv6 address "::", port 5432
db-1       | 2026-02-10 19:11:38.326 UTC [1] LOG:  listening on Unix socket "/var/run/postgresql/.s.PGSQL.5432"
db-1       | 2026-02-10 19:11:38.385 UTC [64] LOG:  database system was shut down at 2026-02-10 19:11:38 UTC
db-1       | 2026-02-10 19:11:38.420 UTC [1] LOG:  database system is ready to accept connections
db-1       | 2026-02-10 19:16:38.483 UTC [62] LOG:  checkpoint starting: time
db-1       | 2026-02-10 19:16:41.469 UTC [62] LOG:  checkpoint complete: wrote 31 buffers (0.2%); 0 WAL file(s) added, 0 removed, 0 recycled; write=2.875 s, sync=0.047 s, total=2.987 s; sync files=11, longest=0.023 s, average=0.005 s; distance=139 kB, estimate=139 kB; lsn=0/19418F0, redo lsn=0/19418B8
k@devserver:~/docker-app$

```

---

## The updated version: a secure configuration, and why we do it this way
The same application on the new VM (`myubuntuserver`, `192.168.56.10`), with slightly improved security. Below we explain not only **what** we did, but also **why**. <br>

### What we are building
One application made of three separate containers that work on one internal network: <br>

- **web** (Nginx) — shows the user the web page and passes requests for `/adminer/` on to Adminer (reverse proxy)
- **db** (PostgreSQL 16) — the database
- **adminer** — a web panel for managing the database

The whole application is started from one file (`docker-compose.yml`) with one command (`docker compose up -d`). This is the main value of Docker Compose: the infrastructure is written as code and can be rebuilt the same way on any server.

### 1. The password in a `.env` file, not in `docker-compose.yml`
```bash
nano ~/docker-app/.env
```
```text
DB_PASSWORD=write_a_strong_password
```
```bash
chmod 600 ~/docker-app/.env
```
**Why:**

- `docker-compose.yml` often goes into git and is shown to others. If the password is in it, it leaks
- `.env` is a separate file that **never** goes into git (add it to `.gitignore`)
- `chmod 600` means only you can read the file
- Docker Compose reads `.env` automatically and gives the `${DB_PASSWORD}` variable its value

### 2. `docker-compose.yml`
```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./nginx/index.html:/usr/share/nginx/html/index.html:ro
      - ./nginx/nginx.conf:/etc/nginx/conf.d/default.conf:ro
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: app_db
      POSTGRES_USER: appuser
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U appuser -d app_db"]
      interval: 5s
      timeout: 3s
      retries: 5
    restart: unless-stopped

  adminer:
    image: adminer:latest
    depends_on:
      - db
    restart: unless-stopped

volumes:
  pgdata:
```

### Why each decision was made
| Decision | Why |
|----------------|-------|
| `ports: "8080:80"` (web) | the ordinary Nginx on the VM (Task 8/9) already uses port 80. We cannot run the container's Nginx on the same port, so we use 8080 on the host |
| `adminer` has no `ports` | the database panel should not be visible directly from outside. It can be reached only through Nginx (`/adminer/`). This way we have one entrance, and the attack surface shrinks |
| `db` has no `ports` | PostgreSQL is only on Docker's internal network (`5432/tcp`). The database cannot be reached from outside; only other containers can connect to it |
| `healthcheck` + `condition: service_healthy` | `web` waits until the database is ready (`pg_isready`). `depends_on` alone only checks that the container has started, not that PostgreSQL is already accepting connections |
| `volumes: pgdata` (named volume) | the database's data is stored outside the container. It is not lost even after `docker compose down`. Deleting it needs a separate `docker volume rm` |
| `:ro` (read-only) mounts | the Nginx container cannot change the files. If the container is compromised, the attacker cannot change the configuration or the page |
| `restart: unless-stopped` | the container starts automatically after a crash or a VM reboot, unless you stopped it by hand |
| `${DB_PASSWORD}` | the password from `.env`, see above |
| `nginx:alpine`, `postgres:16-alpine` | Alpine-based images are smaller (less space, fewer vulnerabilities) |
| service names (`db`, `adminer`) | Docker's internal DNS resolves the names by itself. In Nginx `proxy_pass http://adminer:8080/`, in Adminer Server = `db`. We do not memorise IPs |

### 3. Starting it
```bash
cd ~/docker-app
```
```bash
docker compose up -d
```
```console
k@myubuntuserver:~/docker-app$ docker compose up -d
[+] Running 42/42
 ✔ adminer Pulled                                                                                20.5s
 ✔ web Pulled                                                                                    13.0s
 ✔ db Pulled                                                                                     31.9s
[+] Running 5/5
 ✔ Network docker-app_default      Created                                                        0.2s
 ✔ Volume docker-app_pgdata        Created                                                        0.0s
 ✔ Container docker-app-db-1       Healthy                                                       32.0s
 ✔ Container docker-app-adminer-1  Started                                                       13.8s
 ✔ Container docker-app-web-1      Started                                                       29.8s
```
`Container docker-app-db-1 Healthy`: first the database became ready, and only after that did `web` start. This is `service_healthy` at work. <br>

### 4. Status and ports
```bash
docker compose ps
```
```console
NAME                   IMAGE                COMMAND                  SERVICE   CREATED          STATUS                    PORTS
docker-app-adminer-1   adminer:latest       "entrypoint.sh docke…"   adminer   35 seconds ago   Up 25 seconds             8080/tcp
docker-app-db-1        postgres:16-alpine   "docker-entrypoint.s…"   db        37 seconds ago   Up 28 seconds (healthy)   5432/tcp
docker-app-web-1       nginx:alpine         "/docker-entrypoint.…"   web       35 seconds ago   Up 5 seconds              0.0.0.0:8080->80/tcp, [::]:8080->80/tcp
```
The `PORTS` column confirms exactly what was said above: <br>

- `web` — `0.0.0.0:8080->80/tcp`: the only service visible from outside
- `adminer` — only `8080/tcp` (internal), not published outside
- `db` — only `5432/tcp` (internal), not published outside
- `db` shows `(healthy)` — the healthcheck passed

### 5. Checking the result
In the VM: <br>
```bash
curl -I http://localhost:8080
```
```console
HTTP/1.1 200 OK
Server: nginx/1.31.8
Date: Tue, 10 Nov 2026 14:05:37 GMT
Content-Type: text/html
Content-Length: 599
```
When checking from the host: <br>
```bash
curl -s -o /dev/null -w "%{http_code}\n" http://192.168.56.10:8080/
```
```bash
curl -s -o /dev/null -w "%{http_code}\n" http://192.168.56.10:8080/adminer/
```
Both return `200` (the web page, and Adminer through Nginx's proxy). To check security, the old direct Adminer port (8081) no longer answers: <br>
```bash
curl -s -o /dev/null -w "%{http_code}\n" --max-time 3 http://192.168.56.10:8081/
```
The result is `000` (no connection) — i.e. the database panel is closed for direct access. <br>

In the browser: `http://192.168.56.10:8080` and `http://192.168.56.10:8080/adminer/`. In Adminer's form: System = PostgreSQL, **Server = `db`** (not an IP), Username = `appuser`, Password = the password from `.env`, Database = `app_db`. <br>

!!! warning "Docker and the firewall (UFW)"
    A port published by Docker (`8080`) bypasses UFW's rules: 8080 does not appear in `ufw status`, but it is open anyway. Our VM is on a Host-Only network, so this is not a problem here. On a real server you must remember it and choose the published ports deliberately (for example `127.0.0.1:8080:80` if it should not be visible from outside).

### 6. Logging in to Adminer
The address (with the form filled in in advance): <br>
```text
http://192.168.56.10:8080/adminer/?pgsql=db&username=appuser&db=app_db
```
`pgsql=db` fills the System/Server fields (PostgreSQL and `db`), `username` and `db` fill the user and the database. All that remains is entering the password (`DB_PASSWORD` from `.env`). The login succeeded, i.e. the application has a connection to the database. <br>

---

## Common problems and how to solve them
Three errors we actually ran into while doing this task. <br>

### Problem 1: `no configuration file provided: not found`
```console
k@myubuntuserver:~$ docker compose up -d
no configuration file provided: not found
k@myubuntuserver:~$ docker compose ps
no configuration file provided: not found
```
**Cause:** `docker compose` looks for `docker-compose.yml` in the **current directory**. We were in `~` (`/home/k`), while the file is in `~/docker-app`. <br>

**The fix:** go into the project directory: <br>
```bash
cd ~/docker-app
```
```bash
docker compose ps
```
or point to the file directly (from any directory): <br>
```bash
docker compose -f ~/docker-app/docker-compose.yml ps
```

### Problem 2: `http://192.168.56.101:8080/...` does not open in the browser
**Cause:** `192.168.56.101` is the old, **dynamic (DHCP)** address. Since Task 3 the VM has the static `192.168.56.10`, and the old address no longer exists. The browser's history or a bookmark keeps the old IP. <br>

**The fix:** use `http://192.168.56.10:8080/`. To make sure which IP you have: <br>
```bash
ip -4 a show enp0s8
```
Checking from the host: <br>
```bash
curl -s -o /dev/null -w "%{http_code}\n" http://192.168.56.10:8080/adminer/
```
`200` means the address is correct. <br>

### Problem 3: `password authentication failed for user "appuser"`
Adminer opens, but on login: <br>
```console
SQLSTATE[08006] [7] connection to server at "db" (172.18.0.3), port 5432 failed: FATAL: password authentication failed for user "appuser"
```
Reading the error matters: `connection to server at "db" (172.18.0.3)` means that the network and the connection **work** (Adminer reached the database); the problem is only the **password**. <br>

**Cause:** the PostgreSQL image reads `POSTGRES_PASSWORD` **only on the first start**, when the `pgdata` volume is empty, and stores the password inside the database. If the password in `.env` is changed later, the database keeps the old one and the new password no longer matches. Other possible causes: the password was typed differently in Adminer, or the `.env` line has an extra space. <br>

**Checking:** `cat -A` shows the file with hidden characters (`$` is the end of the line): <br>
```bash
cd ~/docker-app
cat -A .env
```
The line must be `DB_PASSWORD=password$`, without spaces or `^M`. <br>

**Fix A: make the password in the database match `.env` (keeps the data)** <br>
```bash
docker compose exec -T db sh -c 'psql -U appuser -d app_db -v pw="$POSTGRES_PASSWORD"' <<< "ALTER USER appuser PASSWORD :'pw';"
```
```console
ALTER ROLE
```
The container reads the password from its own environment (`$POSTGRES_PASSWORD`, which comes from `.env`), so the password does not show in the command and does not stay in the terminal history. <br>

**Fix B: recreating the database (new and empty)** <br>
```bash
docker compose down -v
```
```bash
docker compose up -d
```
`-v` deletes the volume, and **all of the database's data is lost**. `up` recreates the database with the current password from `.env`. Use it only if there is nothing important in the database. <br>

!!! tip "The lesson"
    Changing the password in `.env` has no effect on an **existing** database. Decide on the password **before the first `docker compose up`**. If you changed it anyway, use fix A (keeping the data) or B (starting over).

!!! info "How we read the errors"
    | Error | What it means |
    |---------|-------------|
    | `no configuration file provided` | `docker compose` was run in the wrong directory |
    | the page does not open in the browser | network/IP/port: check the address and `docker compose ps` |
    | `connection to server at "db" ... failed: password authentication` | the network works, the password does not match |
    | `could not translate host name "db"` | the `db` service is not running or is on another network |
