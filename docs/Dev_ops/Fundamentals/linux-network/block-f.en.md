# Block F: service, troubleshooting, backup (21-25)

## Task 21: the server as a service

First stop the server you started by hand (`Ctrl+C`).

```bash
sudo tee /etc/systemd/system/linux-practice-web.service > /dev/null <<'UNIT'
[Unit]
Description=Linux practice web server

[Service]
Type=simple
User=<user>
ExecStart=/usr/bin/python3 -m http.server 8080 --bind 127.0.0.1 --directory /srv/linux-practice/files/web
Restart=no

[Install]
WantedBy=multi-user.target
UNIT
sudo systemctl daemon-reload && sudo systemctl start linux-practice-web.service
systemctl status linux-practice-web.service --no-pager; sudo ss -tlnp | grep ':8080'
sudo journalctl -u linux-practice-web.service -n 5 --no-pager
```

⚠️ The service became `failed`: `OSError: [Errno 98] Address already in use`. The manual server was still running. We found its PID with `ss`, verified it with `ps`, stopped it with `kill` and started the service again.

✅ `active (running)`, the PID in `ss` equals `Main PID`.

## Task 22: 404 or a stopped service

```bash
curl -sS -i http://127.0.0.1:8080/nope.html | head -1
sudo systemctl stop linux-practice-web.service
ping -c 2 127.0.0.1; sudo ss -tlnp | grep ':8080'; curl -sS -i http://127.0.0.1:8080/nope.html
sudo systemctl start linux-practice-web.service
```

| Check | Service running | Service stopped |
|---|---|---|
| `ping` | answers | answers |
| `ss` | 8080 listening | nobody |
| `curl` | `404 File not found` | `(7) Failed to connect` |

🔴 `404`: the server answered, the page is missing. `(7)`: there is nobody to answer.

## Task 23: the name stops working

```bash
sudo sed -i '/lab-web\.test/d' /etc/hosts
curl -sS -i http://lab-web.test:8080/ ; curl -sS -i http://127.0.0.1:8080/
echo "127.0.0.1 lab-web.test" | sudo tee -a /etc/hosts
```

✅ By name `(6) Could not resolve host`, by IP `200`. The request stops at name resolution. After restoring, both return `200`.

## Task 24: "the page does not open"

| Item | Note |
|---|---|
| Symptom | the `lab-web.test` page does not open |
| Checks | by name `(6)`, by IP `200`, service `active` |
| Cause | the entry in `/etc/hosts` was gone |
| Result | after restoring, `200` by name too |

```mermaid
flowchart TD
    Q["page does not open"] --> A{"getent: does the<br>name resolve?"}
    A -->|no| A1["DNS or /etc/hosts"]
    A -->|yes| B{"ping: does the<br>machine answer?"}
    B -->|no| B1["network, route"]
    B -->|yes| C{"ss: is anyone<br>listening?"}
    C -->|no| C1["service: status, journalctl"]
    C -->|yes| D["curl: HTTP code<br>404 = no such page"]
```

## Task 25: backup and wrap up

```bash
tar -czf ~/network-backup.tar.gz -C /srv/linux-practice/files network -C /etc/systemd/system linux-practice-web.service && tar -tzf ~/network-backup.tar.gz
mkdir ~/restore-network && tar -xzf ~/network-backup.tar.gz -C ~/restore-network
diff -r /srv/linux-practice/files/network ~/restore-network/network && diff /etc/systemd/system/linux-practice-web.service ~/restore-network/linux-practice-web.service && echo "restored copy matches"
sudo systemctl stop linux-practice-web.service; sudo systemctl disable linux-practice-web.service
sudo sed -i '/lab-web\.test/d' /etc/hosts
```

✅ The restored copy matches, the service is `disabled` and `inactive`, and the `/etc/hosts` entry is removed.
