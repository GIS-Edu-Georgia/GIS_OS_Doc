# Task 17 — SSL Certificate

## Architecture

```mermaid
flowchart LR
    subgraph BROWSER["🌐 Browser"]
        U["User"]
    end

    subgraph HOST["🖥️ Host — devserver"]
        HTTP[":80\nHTTP"]
        HTTPS[":443\nHTTPS + SSL"]
    end

    subgraph DOCKER["🐳 Docker Containers"]
        NW["Nginx\n:8080"]
        AD["Adminer\n:8081"]
    end

    U -->|"http://..."| HTTP
    HTTP -->|"301 Redirect"| HTTPS
    U -->|"https://..."| HTTPS
    HTTPS -->|"/ → :8080"| NW
    HTTPS -->|"/adminer/ → :8081"| AD
```

Generating the SSL certificate:
```bash
sudo mkdir -p /etc/nginx/ssl
```
```bash
sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout /etc/nginx/ssl/server.key \
  -out /etc/nginx/ssl/server.crt \
  -subj "/C=GE/ST=Imereti/L=Kutaisi/O=DevServer/CN=devserver"
```

```console
k@devserver:~/docker-app$ sudo mkdir -p /etc/nginx/ssl
k@devserver:~/docker-app$ sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout /etc/nginx/ssl/server.key \
  -out /etc/nginx/ssl/server.crt \
  -subj "/C=GE/ST=Imereti/L=Kutaisi/O=DevServer/CN=devserver"
...+...+.....+......+.+......+..+.
-----
k@devserver:~/docker-app$
```


### The command's parameters

| Parameter | Purpose |
|-----------|-------------|
| `req -x509` | generate a self-signed certificate (not a CSR) |
| `-nodes` | the private key is not encrypted with a password (No DES) |
| `-days 365` | the certificate is valid for 1 year |
| `-newkey rsa:2048` | generate a new 2048-bit RSA key |
| `-keyout` | where to save the private key |
| `-out` | where to save the certificate |
| `-subj` | the certificate's metadata (country, city, organisation, hostname) |

Two files are created as a result:

| File | What it is |
|-------|---------|
| `server.key` | the private key — secret, never share it with anyone |
| `server.crt` | the certificate — public, sent to the client during the TLS handshake |

> 💡 **Self-signed vs CA-signed:** a self-signed certificate shows a warning in the browser, because no trusted Certificate Authority (CA) vouches for it. In production a certificate from Let's Encrypt or another CA is used. For learning and development environments a self-signed one is entirely sufficient.




## Updating the Nginx configuration:

```bash
sudo nano /etc/nginx/sites-available/docker-proxy
```

```nginx
server {
    listen 80;
    server_name _;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl;
    server_name _;

    ssl_certificate /etc/nginx/ssl/server.crt;
    ssl_certificate_key /etc/nginx/ssl/server.key;

    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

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



Checking and restarting:

```bash
sudo nginx -t
```

```console
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
k@devserver:~/docker-app$
```

```bash
sudo systemctl restart nginx
```

### Explaining the configuration

**The first `server` block (HTTP → HTTPS redirect):**

`return 301 https://$host$request_uri;` — any HTTP request is redirected to HTTPS with status 301 (Permanent Redirect). `$host` and `$request_uri` keep the original address.

**The second `server` block (HTTPS):**

| Directive | Purpose |
|-----------|-------------|
| `listen 443 ssl` | listen on the HTTPS port with SSL |
| `ssl_certificate` | the path to the certificate file |
| `ssl_certificate_key` | the path to the private key file |
| `ssl_protocols TLSv1.2 TLSv1.3` | only modern, secure protocols |
| `ssl_ciphers HIGH:!aNULL:!MD5` | strong ciphers, weak ones excluded |

> 💡 The `location` blocks are unchanged from Task 16 — the reverse proxy logic stays the same, it just works behind SSL now.




## Allowing HTTPS in the firewall

Port 443 (HTTPS) must be open in the firewall:

```bash
sudo ufw allow 'Nginx Full'
sudo ufw status
```

```
Status: active

To                         Action      From
--                         ------      ----
22/tcp                     ALLOW       Anywhere
80/tcp                     ALLOW       Anywhere
443                        ALLOW       Anywhere
Nginx Full                 ALLOW       Anywhere
...
```

> 💡 The `Nginx Full` profile opens ports 80 (HTTP) and 443 (HTTPS) at the same time. Both are needed — 80 for the redirect, 443 for the HTTPS traffic.

```console
k@devserver:~/docker-app$ sudo ufw allow 'Nginx Full'
Rule added
Rule added (v6)
k@devserver:~/docker-app$ sudo ufw status
Status: active

To                         Action      From
--                         ------      ----
22/tcp                     ALLOW       Anywhere
80/tcp                     ALLOW       Anywhere
443                        ALLOW       Anywhere
Nginx HTTP                 ALLOW       Anywhere
Nginx Full                 ALLOW       Anywhere
22/tcp (v6)                ALLOW       Anywhere (v6)
80/tcp (v6)                ALLOW       Anywhere (v6)
443 (v6)                   ALLOW       Anywhere (v6)
Nginx HTTP (v6)            ALLOW       Anywhere (v6)
Nginx Full (v6)            ALLOW       Anywhere (v6)

k@devserver:~/docker-app$
```

## Testing from the terminal:
```bash
curl -k https://localhost
```

> The `-k` flag trusts the self-signed certificate


### Testing the HTTP → HTTPS redirect

```bash
curl -I http://localhost
```

The expected answer:
```
HTTP/1.1 301 Moved Permanently
Location: https://localhost/
```


### From the browser

`https://192.168.56.101/` — the browser shows a warning: **"Your connection is not private"**. This is normal for a self-signed certificate.

**Advanced → Proceed** (or **Accept the Risk**) — after this the Docker app shows over HTTPS.

`http://192.168.56.101/` — is redirected automatically to `https://`.

> ✅ HTTPS works, and the HTTP → HTTPS redirect works.



## The result

### SSL/TLS in short

The SSL/TLS protocol does two things: it confirms the server's identity (authentication) and encrypts the traffic (encryption). For this we need two files — a private key and a certificate. During the TLS handshake the server sends the client its certificate, the client checks it, then they agree on a session key and the traffic is encrypted.

### Self-signed vs Let's Encrypt

A self-signed certificate is ideal for learning and development — it needs no domain name, needs no internet, and is generated instantly. In production we would use Let's Encrypt — it is free, renews automatically, and browsers trust it.

### SSL Termination

SSL termination means that the HTTPS connection ends at the reverse proxy. Communication between the proxy and the Docker containers happens over plain HTTP (on `127.0.0.1`). This is normal practice — localhost traffic never leaves the server and needs no encryption.

```console
Browser ──HTTPS──▶ Nginx Proxy ──HTTP──▶ Docker Containers
        encrypted      └─ SSL Termination    unencrypted
                                               (localhost)

```

---

## The updated version: HTTPS on the new VM (`192.168.56.10`)

Above, the old environment is described (`devserver`, one proxy in front of Docker). On the new VM we have SSL on the `mgawm` site, and the certificate is issued for the IP. <br>

```mermaid
flowchart TD
    B["Browser<br>https://192.168.56.10"] -->|"TLS handshake :443"| N["Nginx<br>server 443 ssl"]
    N -->|"returns the certificate<br>selfsigned.crt"| B
    B -->|"cannot verify the CA:<br>warning → Proceed"| N
    N -->|"encrypted session<br>TLS 1.3"| S["/var/www/mgawm"]
    H["http://:80"] --> N2["Nginx server 80"]
    N2 --> S
```

### 1. The certificate
```bash
sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout /etc/ssl/private/selfsigned.key \
  -out /etc/ssl/certs/selfsigned.crt \
  -subj "/CN=192.168.56.10" \
  -addext "subjectAltName=IP:192.168.56.10,DNS:app.test"
sudo chmod 600 /etc/ssl/private/selfsigned.key
```

| Part | Why |
|--------|-------|
| `-addext subjectAltName=IP:...,DNS:...` | modern browsers no longer rely on the `CN` alone; the IP/hostname must be in the SAN field |
| `-nodes` | the key has no password, so that Nginx starts by itself on a restart |
| `chmod 600` | only root should be able to read the key |
| `/etc/ssl/private` and `/etc/ssl/certs` | Ubuntu's standard places: the key is in a closed directory |

### 2. Nginx: a separate `server` block on 443
```nginx
server {
    listen 443 ssl;
    listen [::]:443 ssl;
    server_name _;

    ssl_certificate     /etc/ssl/certs/selfsigned.crt;
    ssl_certificate_key /etc/ssl/private/selfsigned.key;
    ssl_protocols       TLSv1.2 TLSv1.3;

    root /var/www/mgawm;
    index index.html;

    location / {
        try_files $uri $uri/ =404;
    }
}
```
`ssl_protocols` disables the old insecure protocols (SSLv3, TLS 1.0/1.1). 443 was already open in the firewall (Task 7). <br>

### 3. Real results
```text
$ sudo ss -tlnp | grep -E ":80|:443"
LISTEN 0 511   0.0.0.0:80    ... nginx
LISTEN 0 511   0.0.0.0:443   ... nginx
LISTEN 0 511   [::]:80       ... nginx
LISTEN 0 511   [::]:443      ... nginx

$ curl -kI https://localhost/
HTTP/1.1 200 OK
Server: nginx/1.28.3 (Ubuntu)
Content-Type: text/html
Content-Length: 3108

$ curl -kI https://192.168.56.10/ | head -n 1     # from the host
HTTP/1.1 200 OK
```
In the browser `https://192.168.56.10` shows a warning (the certificate is self-signed); **Advanced → Proceed**, and the site opens. `-k` in curl means "do not check the certificate's trust". <br>

### 4. The errors we ran into
| Problem | Cause and fix |
|----------|----------------------|
| `curl: (7) Failed to connect to localhost port 443`, `ss` empty | the `ssl_certificate` lines ended up in the existing `listen 80` block, and there was no `listen 443 ssl` at all. `nginx -t` does not catch this, so always check <code>ss -tlnp &#124; grep :443</code> |
| `unknown directive "sudo"` | the `sudo tee ... <<EOF` command was typed into nano as text. The command must be run in the terminal; in nano you write only the config text |
| `unknown directive "EOFserver"` | `EOF` and the old block were left in the file. `sudo sed -i '44,$d' file` removed the extra lines |
| `ls: cannot open '/etc/ssl/private/selfsigned.key'` | normal: the directory belongs to root, use `sudo ls` |

!!! tip "Why we need HTTPS"
    Over HTTP, passwords and data travel across the network in the clear. TLS encrypts the traffic and verifies the server's identity. A self-signed certificate encrypts, but nobody vouches for the identity, so the browser warns. For a real site Let's Encrypt is used.
