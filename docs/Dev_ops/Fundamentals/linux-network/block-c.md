# ბლოკი C: DNS (7-9)

```mermaid
flowchart LR
    A["dig / curl"] --> H{"/etc/hosts-ში<br>წერია?"}
    H -->|კი| IP["IP მისამართი"]
    H -->|არა| S["127.0.0.53<br>systemd-resolved"] --> U["10.0.2.3<br>ნამდვილი DNS"] --> NET(("ინტერნეტის DNS"))
```

(`getent` და `curl` `/etc/hosts`-ს ამოწმებს. `dig` პირდაპირ DNS სერვერს ეკითხება.)

## Task 07: ჩანაწერების ტიპები

```bash
for t in A AAAA NS MX TXT; do echo "-- $t --"; dig example.com $t +noall +answer; done | tee -a $D
```

| ტიპი | რას ინახავს | ჩვენი შედეგი (`example.com`) |
|---|---|---|
| `A` | IPv4 | ორი მისამართი, TTL 90 |
| `AAAA` | IPv6 | ორი მისამართი, TTL 15 |
| `NS` | დომენის DNS სერვერები | ორი Cloudflare სერვერი, TTL 86400 |
| `MX` | ფოსტის სერვერი | `0 .` (ფოსტას არ იღებს) |
| `TXT` | ტექსტი | `v=spf1 -all` (ფოსტა არ იგზავნება) |

🔴 **TTL**: რამდენი წამით შეიძლება პასუხის დამახსოვრება.

## Task 08: dig და nslookup

```bash
dig qgis.ge; nslookup qgis.ge
cat /etc/resolv.conf; resolvectl status enp0s3 --no-pager
```

✅ ორივემ `127.0.0.53` გამოიყენა, რაც `/etc/resolv.conf`-ს ემთხვევა. ნამდვილი DNS `resolvectl`-ში ჩანს: `10.0.2.3`. `dig` ნაგულისხმევად მხოლოდ `A`-ს აბრუნებს, `nslookup` IPv6-საც.

## Task 09: /etc/hosts

```bash
echo "127.0.0.1 lab-web.test" | sudo tee -a /etc/hosts
getent hosts lab-web.test | tee -a $D
```

✅ `127.0.0.1 lab-web.test`. ეს სახელი მხოლოდ ამ მანქანაზე არსებობს.

⚠️ `tee -a` ყოველ გაშვებაზე ახალ ხაზს ამატებს, ამიტომ ერთხელ გაუშვი.
