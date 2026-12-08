# ბლოკი D: ქსელი და backup (26-30)

## Task 26: IP მისამართები

```bash
ip -br -4 addr; ip route show default
```

ჩვენს VirtualBox VM-ზე:

| ინტერფეისი | მისამართი | რა არის |
|---|---|---|
| `lo` | `127.0.0.1` | თვით მანქანა |
| `enp0s3` | `10.0.2.15` | NAT, აქ გადის `default` მარშრუტი |
| `enp0s8` | `192.168.56.x` | host-only, ამით ვუერთდებით SSH-ით |

## Task 27: ping 127.0.0.1

```bash
hostname; ping -c 4 127.0.0.1
```

გაუშვი VM-ზეც და შენს კომპიუტერზეც. ✅ ორივეგან 4/4, 0% დანაკარგი.
🔴 `127.0.0.1` ყოველთვის ის მანქანაა, სადაც ბრძანებას უშვებ.

## Task 28: DNS

```bash
resolvectl query example.com
getent ahosts example.com
```

✅ დაბრუნდა რამდენიმე მისამართი: ორი IPv4 და ორი IPv6.

## Task 29: პორტები და SSH კავშირი

```bash
sudo ss -tlnp
echo $SSH_CONNECTION; ss -tn state established
```

✅ SSH უსმენს პორტ `22`-ს (`sshd` და `systemd`). `$SSH_CONNECTION` (კლიენტის IP და პორტი, სერვერის IP და პორტი) ემთხვევა `ss`-ის ერთ-ერთ კავშირს.

## Task 30: backup, აღდგენა, დასრულება

```bash
tar -czf ~/linux-practice-backup.tar.gz -C /srv/linux-practice files backups && tar -tzf ~/linux-practice-backup.tar.gz
mkdir ~/restore-check && tar -xzf ~/linux-practice-backup.tar.gz -C ~/restore-check
diff -r /srv/linux-practice/files ~/restore-check/files && diff -r /srv/linux-practice/backups ~/restore-check/backups && echo "აღდგენილი ემთხვევა"
sudo systemctl stop linux-practice.service; sudo systemctl disable linux-practice.service
echo "enabled: $(systemctl is-enabled linux-practice.service) | active: $(systemctl is-active linux-practice.service)"
```

✅ სიაში `.ssh` და პაროლები არ არის, `აღდგენილი ემთხვევა`, ბოლოს `disabled` და `inactive`.
