# ბლოკი E: HTTP და curl (14-20)

## Task 14: საცდელი სერვერი

```bash
sudo ss -tlnp | grep ':8080' || echo "8080 თავისუფალია"
mkdir -p /srv/linux-practice/files/web && echo "<h1>Practice page</h1>" > /srv/linux-practice/files/web/index.html
python3 -m http.server 8080 --bind 127.0.0.1 --directory /srv/linux-practice/files/web     # ცალკე სესიაში
```

🔴 `--bind 127.0.0.1`: გვერდი მხოლოდ VM-იდან იხსნება.

## Task 15: PID, მფლობელი, nc

```bash
sudo ss -tlnp | grep ':8080'
ps -p <PID> -o pid,user,cmd
nc -zv 127.0.0.1 8080; nc -zv 127.0.0.1 8081
```

✅ `8080`: `succeeded`. `8081`: `Connection refused`.

⚠️ `ps -p <29118>` დაგვეწერა და მივიღეთ `syntax error`. `<PID>`-ის ნაცვლად იწერება მხოლოდ რიცხვი, ფრჩხილების გარეშე.

💡 `nc` პასუხს შეცდომების არხით ბეჭდავს. ფაილში ჩასაწერად: `(nc ... ) 2>&1 | tee -a $D`.

## Task 16: IP-ით და სახელით

```bash
curl -i http://127.0.0.1:8080/
curl -i http://lab-web.test:8080/
```

✅ ორივეზე `200 OK` და ერთი და იგივე HTML.

## Task 17: GET და HEAD

```bash
curl -sS -D - -o /srv/linux-practice/files/network/page.html http://127.0.0.1:8080/
curl -I http://127.0.0.1:8080/
```

✅ ორივეზე `200`, `Content-type: text/html`. 🔴 GET შიგთავსსაც აბრუნებს, HEAD მხოლოდ ჰედერებს.

## Task 18: გადამისამართება

```bash
mkdir -p /srv/linux-practice/files/web/sub && echo "<h1>Sub page</h1>" > /srv/linux-practice/files/web/sub/index.html
curl -i http://127.0.0.1:8080/sub
curl -iL http://127.0.0.1:8080/sub
```

```mermaid
sequenceDiagram
    participant C as curl
    participant S as სერვერი
    C->>S: GET /sub
    S-->>C: 301, Location: /sub/
    C->>S: GET /sub/  (მხოლოდ -L-ით)
    S-->>C: 200 OK
```

## Task 19: POST (JSON)

```bash
N=/srv/linux-practice/files/network
echo '{"name":"test-user","course":"linux","score":10}' > $N/request.json
curl -sS -i -X POST -H "Content-Type: application/json" --data @$N/request.json https://httpbin.org/post
```

✅ `HTTP/2 200`, პასუხის `"json"` ველში ჩვენი მონაცემები.

💡 ლექტორის API-ს ნაცვლად საცდელი სერვისი `httpbin.org` გამოვიყენეთ. თუ ლექტორმა მისამართი მოგცა, ის ჩასვი. მხოლოდ გამოგონილი მონაცემები გაგზავნე; პასუხში შენი საჯარო IP-ც (`origin`) ჩანს.

## Task 20: დრო

```bash
for u in http://127.0.0.1:8080/ https://example.com/; do echo "-- $u"; for i in 1 2 3; do curl -sS -o /dev/null -w "connect=%{time_connect} total=%{time_total}\n" $u; done; done
```

| მისამართი | საშ. connect | საშ. total |
|---|---|---|
| ლოკალური HTTP | 0.26 ms | 2.1 ms |
| `https://example.com/` | 6.3 ms | 41 ms |

💡 HTTPS ნელია: პაკეტი ინტერნეტში გადის და საჭიროა TLS handshake.
