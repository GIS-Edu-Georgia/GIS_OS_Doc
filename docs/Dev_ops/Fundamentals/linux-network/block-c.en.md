# Block C: DNS (7-9)

```mermaid
flowchart LR
    A["dig / curl"] --> H{"written in<br>/etc/hosts?"}
    H -->|yes| IP["IP address"]
    H -->|no| S["127.0.0.53<br>systemd-resolved"] --> U["10.0.2.3<br>real DNS"] --> NET(("Internet DNS"))
```

(`getent` and `curl` check `/etc/hosts`. `dig` asks the DNS server directly.)

## Task 07: record types

```bash
for t in A AAAA NS MX TXT; do echo "-- $t --"; dig example.com $t +noall +answer; done | tee -a $D
```

| Type | Holds | Our result (`example.com`) |
|---|---|---|
| `A` | IPv4 | two addresses, TTL 90 |
| `AAAA` | IPv6 | two addresses, TTL 15 |
| `NS` | the domain's DNS servers | two Cloudflare servers, TTL 86400 |
| `MX` | mail server | `0 .` (accepts no mail) |
| `TXT` | text | `v=spf1 -all` (sends no mail) |

🔴 **TTL**: how many seconds an answer may be remembered.

## Task 08: dig and nslookup

```bash
dig qgis.ge; nslookup qgis.ge
cat /etc/resolv.conf; resolvectl status enp0s3 --no-pager
```

✅ Both used `127.0.0.53`, matching `/etc/resolv.conf`. The real DNS server shows in `resolvectl`: `10.0.2.3`. By default `dig` returns only `A`, `nslookup` returns IPv6 as well.

## Task 09: /etc/hosts

```bash
echo "127.0.0.1 lab-web.test" | sudo tee -a /etc/hosts
getent hosts lab-web.test | tee -a $D
```

✅ `127.0.0.1 lab-web.test`. This name exists only on this machine.

⚠️ `tee -a` adds a new line on every run, so run it once.
