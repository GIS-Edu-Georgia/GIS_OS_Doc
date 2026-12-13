# Linux: ქსელის პრაქტიკა (ლექციები 9-10)

> **ვისთვისაა:** ვისაც წინა ორი პრაქტიკა გავლილი აქვს და უნდა შეასრულოს 25 ამოცანა ქსელზე: IP, subnet, DNS, `ping`, `ss`, HTTP, `curl`, სერვისი და დიაგნოსტიკა.
> **როგორ გამოიყენო:** ბრძანება თვითონ აკრიფე. ყოველ ამოცანას აქვს ბრძანება, **რატომ** და **რა უნდა ნახო**.

| ნიშანი | მნიშვნელობა |
|---|---|
| 🔴 | ზეპირად უნდა იცოდე |
| 💡 | რატომ ვაკეთებთ ამას |
| ✅ | რა გამოგვივიდა |
| ⚠️ | შეცდომა, რომელიც ჩვენც დაგვემართა |

## ჩვენი ლაბის ქსელი

```mermaid
flowchart TB
    NET(("ინტერნეტი")) --- GW["VirtualBox NAT<br>gateway 10.0.2.2, DNS 10.0.2.3"]
    GW ---|"enp0s3: 10.0.2.15/24"| VM["VM (Ubuntu Server)<br>lo: 127.0.0.1"]
    VM ---|"enp0s8: 192.168.56.102/24"| HOST["ლეპტოპი 192.168.56.1<br>SSH: VM პორტი 22"]
```

## დაწყებამდე

VirtualBox-ში **snapshot** გააკეთე. შემდეგ შეამოწმე ხელსაწყოები:

```bash
for c in ip dig nslookup ping traceroute ss nc curl python3 ipcalc; do command -v $c >/dev/null && echo "OK $c" || echo "აკლია $c"; done
```

თუ რამე აკლია:

```bash
sudo apt update && sudo apt install -y bind9-dnsutils traceroute netcat-openbsd ipcalc curl
```
