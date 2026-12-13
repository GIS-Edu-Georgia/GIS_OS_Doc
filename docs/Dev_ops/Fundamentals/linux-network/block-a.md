# ბლოკი A: VM-ის ქსელი (1-3)

## Task 01: საქაღალდე და ფაილი

```bash
mkdir -p /srv/linux-practice/files/network
D=/srv/linux-practice/files/network/diagnostics.txt
```

💡 `| tee -a $D` შედეგს ეკრანზეც აჩვენებს და ფაილშიც ამატებს. `$D` მხოლოდ **ამ სესიაში** არსებობს.

⚠️ ახალ SSH სესიაში `$D` არ გვქონდა და მივიღეთ `$D: ambiguous redirect`. გამოსავალი: ცვლადის თავიდან განსაზღვრა.

## Task 02: ინტერფეისები და მარშრუტები

```bash
ip -br addr | tee -a $D; ip route | tee -a $D
ip -6 addr show enp0s3 | tee -a $D
```

| ინტერფეისი | მისამართი | რისთვის |
|---|---|---|
| `lo` | `127.0.0.1/8` | მანქანა საკუთარ თავს ელაპარაკება |
| `enp0s3` | `10.0.2.15/24` | ინტერნეტში გასასვლელი (NAT) |
| `enp0s8` | `192.168.56.102/24` | SSH ლეპტოპიდან (host-only) |

✅ `default via 10.0.2.2 dev enp0s3`. `enp0s3`-ს IPv6-იც აქვს: `fd17:...` (კერძო) და `fe80::...` (link-local, მხოლოდ იმავე სეგმენტში).

🔴 **default gateway** არის ის, ვისაც პაკეტს ვაძლევთ, როცა მიმღები ლოკალურ ქსელში არ არის.

## Task 03: კერძო თუ საჯარო, DHCP თუ სტატიკური

```bash
ip -4 addr show enp0s3 | tee -a $D
sudo cat /etc/netplan/*.yaml | tee -a $D
ip -4 addr show enp0s8; networkctl status enp0s8 --no-pager
```

🔴 კერძო დიაპაზონები: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.

✅ `10.0.2.15` კერძოა და DHCP-ით მიღებული: `dynamic`, `dhcp4: true`, `proto dhcp`. `enp0s8` netplan-ში არ წერია, მაგრამ ისიც DHCP-ითაა (`acquired from 192.168.56.100`).

💡 netplan `macaddress`-ით ცნობს ინტერფეისს. VM-ის გადატანისას ახალი MAC რომ დაგენერირდეს, ქსელი შეიძლება ვერ ამოვიდეს.
