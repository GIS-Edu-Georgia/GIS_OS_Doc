# Accessing the VM from a phone (Tailscale + Electerm)

**Goal:** from a phone (over mobile data or another Wi-Fi) we connect to the VM with SSH and open its web pages. No port is opened to the internet.

## Why it does not work directly
The VM's address `192.168.56.10` is on a Host-Only network: it exists only inside the computer. The phone has no connection to that network. The solution is **Tailscale**: a private network (a tailnet) that creates an encrypted tunnel between your devices (WireGuard). Once Tailscale is installed on the VM, the VM becomes visible to the phone at the address `100.x.y.z`.

```mermaid
flowchart TD
    P["📱 Phone<br>Electerm + Tailscale"] -->|"encrypted tunnel<br>WireGuard"| V["🖥️ VM myubuntuserver<br>Tailscale 100.x.y.z"]
    V -->|":22"| S["sshd<br>key-based login"]
    V -->|":80"| N["Nginx<br>app.test + 100.x block"]
    N -->|"proxy_pass"| D["🐳 Docker 127.0.0.1:8080"]
    PC["💻 Computer"] -->|"Host-Only 192.168.56.10"| V
    PC -.->|"Electerm sync<br>encrypted Gist"| G["GitHub Gist"]
    P -.->|"Electerm sync"| G
```

## Part 1: adding the VM to the tailnet
In the VM (`k@myubuntuserver`): <br>
```bash
curl -fsSL https://tailscale.com/install.sh | sh
sudo tailscale up
tailscale ip -4
```
`tailscale up` prints a link. Open it in a browser and sign in with **the same account** you use for Tailscale on the phone. `tailscale ip -4` shows the address (in our case `100.x.y.z`). <br>

| Step | Why |
|--------|-------|
| Tailscale on the VM, not on the computer | installing it on the computer would need a subnet router to expose `192.168.56.0/24` to the phone; on the VM it becomes a member directly |
| The same account | a tailnet only joins the devices of one account |
| No new firewall rule | 22 and 80 are already open (Task 7), and the traffic arrives over the tailnet, not from the internet |

## Part 2: the web page from the phone
Nginx picks a server block by the `Host` header, while the phone comes in by IP. So the Tailscale IP has to be added to the `server_name` of the `app.test` block: <br>
```bash
sudo sed -i 's/server_name app.test;/server_name app.test 100.x.y.z;/' /etc/nginx/sites-available/mgawm
sudo nginx -t && sudo systemctl reload nginx
```
On the phone (with Tailscale on), open `http://100.x.y.z/`: you see "Docker App". <br>

!!! tip "Why `http`, not `https`"
    The certificate (Task 17) is issued for `192.168.56.10` and port 443 returns `mgawm`, so on the Tailscale IP `https` shows a warning and does not open the Docker app.

## Part 3: SSH from the phone (Electerm)
Password login is disabled (Task 4), so we use the same SSH key you have on the computer, whose public part is already in `authorized_keys` on the VM. Electerm's **sync** carries the bookmarks (together with the keys) over to the phone. <br>

### 3.1. Preparing sync (GitHub Gist)
1. **Gist:** https://gist.github.com → a file `electerm.json` with the content `{}` → **Create secret gist**. The long code at the end of the URL is the **Gist ID**.
2. **Token:** GitHub → Settings → Developer settings → Personal access tokens → **Tokens (classic)** → a new one, scope **only `gist`**, an expiry of e.g. 90 days. Fine-grained tokens do not support Gists.
3. **On the computer:** Electerm → Settings → Sync → **github**: the token, the Gist ID, an **Encrypt Password** (long, 12+ characters) → **Upload settings**.
4. **On the phone:** the same token, the same Gist ID, **the same Encrypt Password** → **Download**.

!!! danger "Security"
    - Treat the token like a password: do not send it to anyone and do not upload it to git. If it leaks, delete it under GitHub → Tokens.
    - Do not write the token into the Gist: the Gist's content is accessible by its link; the token goes only into Electerm's field.
    - The **Encrypt Password** protects the data uploaded to the Gist (the bookmarks and the private key). A weak password = weak protection. It must be the same on both devices.
    - Lock the phone with a PIN/biometrics: the private key is on it. If you lose it, change the key and delete the old public line from `~/.ssh/authorized_keys`.

### 3.2. A new bookmark for the phone
The bookmark downloaded from the computer points to `192.168.56.10` and will not work on the phone. Create **a separate bookmark** (leave the old one untouched, so you do not lose it on the computer): <br>

| Field | Value |
|------|-------------|
| Host | `100.x.y.z` (the VM's Tailscale IP) |
| Port | `22` |
| Username | `k` |
| Key | the same one that was downloaded by sync |

On the phone **Tailscale must be on**. The computer does not need it, because `192.168.56.10` is directly visible there. <br>

## Problems we ran into
| Symptom | Cause | Fix |
|----------|--------|-------------|
| `Sync data error: status: 404 Not Found` | the Gist ID was wrong: my illustrative example was entered instead of the real code (or the token lacks the `gist` scope) | open the real Gist in the browser and copy only the final code from the URL |
| 404 on Download, no Upload yet | the first Upload must be done on one device | first **Upload** on the computer, then **Download** on the phone |
| `timed out while waiting for handshake` | the bookmark had `192.168.56.10` (the Host-Only network is unreachable for the phone) | a separate bookmark for `100.x.y.z`, with Tailscale on |
| `100.x` does not open on the phone either | another VPN was running at the same time and Tailscale was switched off (Android allows one VPN) | turn off the other VPN and turn Tailscale on |

## Quick check
- `http://100.x.y.z/` in the phone's browser opens the Docker app ✔
- The Electerm bookmark opens a terminal, `whoami` → `k`, `hostname` → `myubuntuserver` ✔
