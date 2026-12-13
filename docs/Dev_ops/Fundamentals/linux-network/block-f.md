# ბლოკი F: სერვისი, დიაგნოსტიკა, backup (21-25)

## Task 21: სერვერი სერვისად

ჯერ ხელით გაშვებული სერვერი გააჩერე (`Ctrl+C`).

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

⚠️ სერვისი `failed` გახდა: `OSError: [Errno 98] Address already in use`. ხელით გაშვებული სერვერი ისევ მუშაობდა. `ss`-ით ვიპოვეთ მისი PID, `ps`-ით გადავამოწმეთ, `kill`-ით გავაჩერეთ და სერვისი თავიდან გავუშვით.

✅ `active (running)`, `ss`-ის PID ემთხვევა `Main PID`-ს.

## Task 22: 404 თუ გაჩერებული სერვისი

```bash
curl -sS -i http://127.0.0.1:8080/nope.html | head -1
sudo systemctl stop linux-practice-web.service
ping -c 2 127.0.0.1; sudo ss -tlnp | grep ':8080'; curl -sS -i http://127.0.0.1:8080/nope.html
sudo systemctl start linux-practice-web.service
```

| შემოწმება | სერვისი მუშაობს | სერვისი გაჩერებული |
|---|---|---|
| `ping` | პასუხობს | პასუხობს |
| `ss` | 8080 უსმენს | არავინ |
| `curl` | `404 File not found` | `(7) Failed to connect` |

🔴 `404`: სერვერმა გიპასუხა, გვერდი არ არის. `(7)`: პასუხის გამცემი არ არის.

## Task 23: სახელი არ მუშაობს

```bash
sudo sed -i '/lab-web\.test/d' /etc/hosts
curl -sS -i http://lab-web.test:8080/ ; curl -sS -i http://127.0.0.1:8080/
echo "127.0.0.1 lab-web.test" | sudo tee -a /etc/hosts
```

✅ სახელით `(6) Could not resolve host`, IP-ით `200`. მოთხოვნა სახელის თარგმნაზე წყდება. აღდგენის შემდეგ ორივე `200`.

## Task 24: „გვერდი არ იხსნება"

| პუნქტი | ჩანაწერი |
|---|---|
| სიმპტომი | `lab-web.test` გვერდი არ იხსნება |
| შემოწმებები | სახელით `(6)`, IP-ით `200`, სერვისი `active` |
| მიზეზი | `/etc/hosts`-ში ჩანაწერი აღარ იყო |
| შედეგი | აღდგენის შემდეგ სახელითაც `200` |

```mermaid
flowchart TD
    Q["გვერდი არ იხსნება"] --> A{"getent: სახელი<br>ითარგმნება?"}
    A -->|არა| A1["DNS ან /etc/hosts"]
    A -->|კი| B{"ping: მანქანა<br>პასუხობს?"}
    B -->|არა| B1["ქსელი, მარშრუტი"]
    B -->|კი| C{"ss: პორტზე<br>უსმენენ?"}
    C -->|არა| C1["სერვისი: status, journalctl"]
    C -->|კი| D["curl: HTTP კოდი<br>404 = გვერდი არ არის"]
```

## Task 25: backup და დასრულება

```bash
tar -czf ~/network-backup.tar.gz -C /srv/linux-practice/files network -C /etc/systemd/system linux-practice-web.service && tar -tzf ~/network-backup.tar.gz
mkdir ~/restore-network && tar -xzf ~/network-backup.tar.gz -C ~/restore-network
diff -r /srv/linux-practice/files/network ~/restore-network/network && diff /etc/systemd/system/linux-practice-web.service ~/restore-network/linux-practice-web.service && echo "აღდგენილი ემთხვევა"
sudo systemctl stop linux-practice-web.service; sudo systemctl disable linux-practice-web.service
sudo sed -i '/lab-web\.test/d' /etc/hosts
```

✅ `აღდგენილი ემთხვევა`, სერვისი `disabled` და `inactive`, `/etc/hosts`-ში ჩანაწერი აღარ არის.
