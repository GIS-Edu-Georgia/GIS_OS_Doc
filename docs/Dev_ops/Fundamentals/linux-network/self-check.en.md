# Self-check

| # | Question | Answer |
|---|---|---|
| 1 | What does `ip route` show? | where packets go, the default gateway |
| 2 | Is `172.20.1.5` private? | yes (`172.16.0.0/12`) |
| 3 | How many hosts in `/27`? | 30 |
| 4 | What is TTL in DNS? | how long an answer may be cached, in seconds |
| 5 | Which record is IPv6? | `AAAA` |
| 6 | What is `127.0.0.53`? | the local `systemd-resolved` |
| 7 | What does `ping -s` do? | changes the payload size |
| 8 | What does `ss -ulnp` show? | UDP sockets with processes |
| 9 | What does `Connection refused` mean? | nobody listens on that port |
| 10 | What does `curl -I` send? | a HEAD request |
| 11 | What is `curl -L` for? | following redirects |
| 12 | Why `Content-Type` in a POST? | tells the server the data format |
| 13 | `time_connect` and `time_total`? | connection time and total time |
| 14 | What if the port is busy? | the server cannot start (`Errno 98`) |
