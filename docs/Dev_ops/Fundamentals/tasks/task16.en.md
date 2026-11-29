# Task 16 — Reverse Proxy Configuration

!!! info "Versions of this page"
    Below comes the earlier version first (the old VM, one site on 80, Adminer on port 8081). At the end of the page is the **updated version** with the new scheme: a separate hostname (`app.test`), keeping the `mgawm` site, and a closed Docker port.


## Architecture
```mermaid
flowchart LR
    subgraph BROWSER["🌐 Browser"]
        U["User"]
    end

    subgraph HOST["🖥️ Host — devserver"]
        NP["Nginx\nReverse Proxy\n:80"]
    end

    subgraph DOCKER["🐳 Docker Containers"]
        NW["Nginx Alpine\nWeb Server\n:8080"]
        AD["Adminer\nDB Panel\n:8081"]
    end

    U -->|"http://.../"| NP
    U -->|"http://.../adminer/"| NP
    NP -->|":80 → :8080"| NW
    NP -->|":80 → :8081"| AD

```

Before this task the user had to give a port (http://...:8080, http://...:8081). With a reverse proxy everything is available on the standard port 80 — it differs only by the URL path.

## Prerequisite

The Docker app must be running:
```bash
cd ~/docker-app
docker compose ps
```
```console
NAME                   IMAGE                SERVICE   STATUS                   PORTS
docker-app-adminer-1   adminer:latest       adminer   Up 19 minutes            0.0.0.0:8081->8080/tcp
docker-app-db-1        postgres:16-alpine   db        Up 19 minutes (healthy)  5432/tcp
docker-app-web-1       nginx:alpine         web       Up 19 minutes            0.0.0.0:8080->80/tcp
```


> ✅ All three services are `Up` — we can continue.


## Creating the reverse proxy configuration


This is the configuration of the host's Nginx (not the Nginx inside Docker). The host's Nginx receives requests on port 80 and forwards them to the matching Docker container.

```bash
sudo nano /etc/nginx/sites-available/docker-proxy
```


```nginx
server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /adminer/ {
        proxy_pass http://127.0.0.1:8081/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```


### Explaining the configuration

**`server_name _;`** — handles a request for any hostname (wildcard).

**`location /`** — a request for the main page is forwarded to Docker's Nginx container (`127.0.0.1:8080`).

**`location /adminer/`** — a request with the `/adminer/` path is forwarded to the Adminer container (`127.0.0.1:8081`).

**The `proxy_set_header` headers:**

| Header | Purpose |
|--------|-------------|
| `Host` | the original hostname is passed to the backend |
| `X-Real-IP` | the client's real IP (not the proxy's) |
| `X-Forwarded-For` | the request's whole path (the proxy chain) |
| `X-Forwarded-Proto` | the original protocol (http/https) |

> 💡 **Why the trailing slash in proxy_pass matters:** `http://127.0.0.1:8081/` (with a slash) means that `/adminer/page` is forwarded as `/page` — i.e. the path prefix is cut off. This is essential for Adminer to work correctly.


## Enabling the site

Removing the old default configuration and enabling the new one with a symbolic link:

```bash
sudo rm /etc/nginx/sites-enabled/default
```
```bash
sudo ln -s /etc/nginx/sites-available/docker-proxy /etc/nginx/sites-enabled/
```

> 💡 Nginx's `sites-available` / `sites-enabled` structure is specific to Debian/Ubuntu. `sites-available` stores all the configurations, and `sites-enabled` the symlinks — only of the active sites.

---


## Checking and applying the configuration

First we check the syntax:

```bash
sudo nginx -t
```

```
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
```

Then we restart Nginx:

```bash
sudo systemctl restart nginx
```

> ⚠️ **Always run `nginx -t` before a restart.** If the configuration has an error and you go straight to `restart`, Nginx will not start and the site goes down.

```console
k@devserver:~/docker-app$ sudo nginx -t
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
```


Restarting Nginx
```bash
sudo systemctl restart nginx
```

Check that the Docker app is running:
```bash
bashcd ~/docker-app
docker compose ps
```

```console
k@devserver:~/docker-app$ cd ~/docker-app
k@devserver:~/docker-app$ docker compose ps
NAME                   IMAGE                COMMAND                  SERVICE   CREATED          STATUS                    PORTS
docker-app-adminer-1   adminer:latest       "entrypoint.sh docke…"   adminer   19 minutes ago   Up 19 minutes             0.0.0.0:8081->8080/tcp, [::]:8081->8080/tcp
docker-app-db-1        postgres:16-alpine   "docker-entrypoint.s…"   db        19 minutes ago   Up 19 minutes (healthy)   5432/tcp
docker-app-web-1       nginx:alpine         "/docker-entrypoint.…"   web       19 minutes ago   Up 19 minutes             0.0.0.0:8080->80/tcp, [::]:8080->80/tcp
k@devserver:~/docker-app$
```

From the terminal (curl)

```bash
curl http://localhost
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

> ✅ The request on port 80 returned the HTML page from Docker's Nginx container (8080).

### From the browser

| URL | Result |
|-----|--------|
| `http://192.168.56.101/` | the Docker web app's page |
| `http://192.168.56.101/adminer/` | the Adminer DB management panel |

> ✅ Both work on the standard port 80 — there is no need to give a port any more.

---



## The concept of a reverse proxy

A reverse proxy is a server that receives the clients' requests and distributes them to the backend server(s). The client does not know that the backends exist — it sees only the proxy.

### Why we need it

- **Hiding the ports** — the user no longer sees the `:8080`, `:8081` ports
- **A single point of access** — everything at one address, distinguished by the URL path
- **Security** — the backend services listen only on `127.0.0.1` and cannot be reached directly from outside
- **For the future** — SSL/TLS termination, load balancing and caching are all done at the proxy level

### Two Nginx instances side by side

In this configuration two Nginx instances are running — this is often confusing:

```
Host Nginx (:80)  →  Docker Nginx (:8080)  →  Static files
                  →  Adminer (:8081)       →  DB Panel
```

**The host's Nginx** is in the role of the reverse proxy and distributes the requests. **Docker's Nginx** is in the role of the web server and serves the static files. In production these two are often merged into one Nginx, but for learning, keeping them separate shows the difference between a proxy and a web server well.

---

## The updated version: the `app.test` virtual host and a closed Docker port
On the new VM (`myubuntuserver`, `192.168.56.10`) the situation changed, and the old scheme no longer works: <br>

- the VM's Nginx already serves the `mgawm` site on 80 (Task 9), and the old configuration, which replaced `default` and forwarded `location /` to Docker, would make that site disappear
- Adminer (in Task 15's secure version) no longer has a port (`8081` no longer exists); Docker's Nginx handles `/adminer/` by itself

The way out: Nginx distributes the requests **by hostname** (a name-based virtual host). `mgawm` stays the default site, and `app.test` goes to Docker. <br>

### The scheme
```mermaid
flowchart LR
    U["🌐 Browser"] -->|"Host: app.test"| N1
    U -->|"192.168.56.10"| N1

    subgraph VM["🖥️ VM — myubuntuserver"]
        N1["Nginx (host)<br/>:80"]
        S["/var/www/mgawm<br/>static site"]
        subgraph DOCKER["🐳 Docker"]
            N2["Nginx (container)<br/>127.0.0.1:8080"]
            AD["Adminer"]
            DB["PostgreSQL"]
        end
    end

    N1 -->|"another hostname"| S
    N1 -->|"app.test → proxy_pass"| N2
    N2 -->|"/adminer/"| AD
    AD --> DB
```
The chain: **browser → the VM's Nginx → Docker's Nginx → Adminer → PostgreSQL**. The VM's Nginx is the only entrance. <br>

### 1. The proxy's configuration
```bash
sudo nano /etc/nginx/sites-available/docker-proxy
```
```nginx
server {
    listen 80;
    listen [::]:80;
    server_name app.test;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

| Line | Why |
|------|-------|
| `server_name app.test` | Nginx uses this block only when the request's `Host` header is `app.test`. Other requests (for example `192.168.56.10`) go to `mgawm` |
| `proxy_pass http://127.0.0.1:8080` | the Docker container listens on 8080 inside the VM |
| `Host $host` | the original hostname is passed to the backend |
| `X-Real-IP`, `X-Forwarded-For` | the backend knows the client's real IP (and not the proxy's) |
| `X-Forwarded-Proto` | the backend knows whether the original protocol was http or https |
| there is no separate `location` for `/adminer/` | Docker's Nginx passes `/adminer/` to Adminer by itself, so the VM's Nginx does not need a duplicate rule |

### 2. Enabling it
```bash
sudo ln -s /etc/nginx/sites-available/docker-proxy /etc/nginx/sites-enabled/
```
Do not delete `mgawm` or any other enabled site. <br>
```bash
sudo nginx -t
```
It should print `syntax is ok` and `test is successful`. <br>
```bash
sudo systemctl reload nginx
```
!!! note "Which site is the default"
    When the `Host` matches no `server_name`, Nginx uses the first block. `sites-enabled/` is read in alphabetical order: `docker-proxy` comes before `mgawm` alphabetically, so it ends up as the first block. For the site's `server_name _;` block (`mgawm`) to stay the default, add `default_server` to both `listen` lines: `listen 80 default_server;` and `listen [::]:80 default_server;`. After that `192.168.56.10` always shows `mgawm`.

### 3. Testing in the VM (with a `Host` header, without the hostname)
```bash
curl -I -H "Host: app.test" http://localhost/
```
The real result: <br>
```text
$ curl -s -H "Host: app.test" http://localhost/ | head -n 5
<!DOCTYPE html>
<html lang="ka">
<head>
  <meta charset="UTF-8">
  <title>Docker App</title>
```
`<title>Docker App</title>` means that the answer comes from the Docker app (the proxy works). `mgawm`'s title is different. Adminer through the proxy: <br>
```bash
curl -I -H "Host: app.test" http://localhost/adminer/
```
and `mgawm` is not broken: <br>
```bash
curl -s -H "Host: 192.168.56.10" http://localhost/ | head -n 5
```

### 4. Binding the hostname on your computer
The browser has to resolve `app.test` to the VM's IP. On the host: <br>
```bash
echo "192.168.56.10 app.test" | sudo tee -a /etc/hosts
```
Now: <br>

- `http://app.test/` — the Docker application, without a port
- `http://app.test/adminer/` — Adminer
- `http://192.168.56.10/` — `mgawm` (unchanged)

`.test` is a reserved domain that is never used on the internet, so it is safe for local testing. We did not take `.local`, because on Linux it conflicts with mDNS and opens slowly. <br>

### 5. Hardening: closing the Docker port
At the moment the application can be reached two ways: through the proxy and directly on `:8080`. On a real server only the proxy should be reachable from outside. In `~/docker-app/docker-compose.yml` change `web`'s `ports`: <br>
```yaml
    ports:
      - "127.0.0.1:8080:80"
```
```bash
cd ~/docker-app
docker compose up -d
```
`127.0.0.1:` leaves the port only inside the VM. After this `http://192.168.56.10:8080/` should no longer answer, while `http://app.test/` works. <br>

The real result in the VM (`docker compose ps`): <br>
```text
docker-app-web-1       nginx:alpine   ...   Up 16 seconds   127.0.0.1:8080->80/tcp
docker-app-adminer-1   adminer:latest ...   Up 4 minutes    8080/tcp
docker-app-db-1        postgres:16-alpine   Up 4 minutes (healthy)   5432/tcp
```
From the host: <br>
```text
$ curl -I http://app.test/
HTTP/1.1 200 OK
Content-Length: 599

$ curl -s http://app.test/ | grep -i "<title>"
  <title>Docker App</title>

$ curl -s http://192.168.56.10/ | grep -i "<title>"
    <title>მოდი! გეძახი ათას წლის მერე</title>

$ curl -I --max-time 3 http://192.168.56.10:8080/
curl: (28) Connection timed out after 3002 milliseconds
```
`app.test` works without a port, while the direct `:8080` is closed (timeout). The test passed. <br>

!!! warning "Why UFW is not enough"
    A port published by Docker bypasses UFW's rules (Task 15), so `8080` cannot be closed with the firewall. The only correct way is binding the port to `127.0.0.1`.

### If it does not work
| Symptom | Possible cause |
|----------|----------------|
| `502 Bad Gateway` | the Docker container is not running or the port is wrong: `docker compose ps` (after step 5 it should show `127.0.0.1:8080->80/tcp`) |
| `app.test` does not open in the browser | the `/etc/hosts` line is missing or wrong: `ping app.test` |
| `app.test` shows you `mgawm` | `server_name` or `Host` does not match: <code>sudo nginx -T &#124; grep server_name</code> |
| `app.test` answers, but `Content-Length` and `<title>` are `mgawm`'s | the proxy's `server` block is not actually in an enabled file. Check `cat -n /etc/nginx/sites-available/mgawm` and `ls -l /etc/nginx/sites-enabled/`; `curl -I` shows only the status and cannot reveal this, so compare the `<title>` |
| `nginx -t` reports an error | syntax: a `;`, `{}` or the `server_name` line |


## Bonus: access from the phone with Tailscale

!!! success "Status"
    Tested: from the phone (with Tailscale) `http://100.x.y.z/` opens the Docker app.

**Why:** `app.test` works only on the host (`/etc/hosts`), and `192.168.56.10` is a Host-Only network that the phone cannot reach. Tailscale creates a private network (a tailnet) between the devices, without opening a port to the internet.

```mermaid
flowchart TD
    P["Phone<br>Tailscale"] -->|"WireGuard, tailnet"| V["VM Tailscale IP 100.x<br>Nginx :80"]
    V -->|"server_name app.test 100.x"| N["proxy_pass"]
    N --> D["Docker 127.0.0.1:8080"]
```

### Way A (chosen): Tailscale on the VM
The VM itself becomes a member of the tailnet, so we need no routing on the host. <br>
```bash
curl -fsSL https://tailscale.com/install.sh | sh
sudo tailscale up
tailscale ip -4
```
`tailscale up` prints a link; authorise with the same account as on the phone. <br>

In Nginx add the VM's Tailscale IP to the `app.test` block: <br>
```nginx
server_name app.test 100.x.y.z;
```
```bash
sudo nginx -t && sudo systemctl reload nginx
```
On the phone turn on Tailscale and open `http://100.x.y.z/`. <br>

| Decision | Why |
|----------------|-------|
| adding the IP to `server_name` | the phone does not know `app.test`, and Nginx chooses the block by the Host header; a request arriving by IP would otherwise land on `mgawm` |
| Tailscale on the VM, not on the host | `192.168.56.0/24` is not visible in the tailnet; a subnet router on the host (`--advertise-routes`, IP forwarding, admin approval) is more complicated |
| no new ufw rule | 80 is already open (Task 7), and nothing is opened to the internet |

!!! warning "A real mistake during testing"
    The first test returned `200 OK` and we thought the proxy worked. In reality the `app.test` block was not in the `mgawm` file, and Nginx returned the `default` site (`mgawm`) for every Host. What told them apart was `Content-Length` (3108 instead of 599) and the `<title>`. The lesson: when testing a proxy, the status code is not enough; compare the page's contents.

### The real result
SSH from the phone (with Electerm's sync) is described separately: [Access from the phone](../setup/phone-access.md).

```text
$ tailscale ip -4
100.x.y.z

$ grep -n server_name /etc/nginx/sites-available/mgawm
4:    server_name _;
17:    server_name app.test 100.x.y.z;
31:    server_name _;

$ sudo nginx -t && sudo systemctl reload nginx
nginx: configuration file /etc/nginx/nginx.conf test is successful
```
After turning on Tailscale on the phone, `http://100.x.y.z/` shows "Docker App", i.e. the request comes into the VM's Nginx through the tailnet and lands on the `app.test` block. <br>

!!! tip "Why `http`"
    The 443 block (Task 17) returns `mgawm`, and the certificate is issued for `192.168.56.10`, so on the Tailscale IP `https` shows a warning and does not open the Docker app. Use `http` for this bonus.
