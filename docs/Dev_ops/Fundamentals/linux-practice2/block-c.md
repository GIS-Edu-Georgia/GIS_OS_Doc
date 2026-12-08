# ბლოკი C: პროცესები და systemd (17-25)

## Task 17: პროცესის პოვნა

სესია 1: `sleep 600`. სესია 2:

```bash
ps -C sleep -o pid,user,etime,cmd
```

## Task 18: გაჩერება და ფონური პროცესი

```bash
kill <PID>          # სესია 2-დან, ზუსტი რიცხვით
sleep 600 &         # ფონში
echo "ტერმინალი თავისუფალია"; jobs -l
```

⚠️ `<PID>` ტექსტად დაგვრჩა და მივიღეთ `syntax error near unexpected token`: `<` და `>` shell-ისთვის გადამისამართებაა, ამიტომ მთელი ხაზი არ შესრულდა.

## Task 19: ps, top, kill

```bash
ps -p <PID> -o pid,user,stat,%cpu,%mem,rss,etime,cmd
top -b -n 1 -p <PID>
kill <PID>; sleep 1; ps -p <PID> || echo "პროცესი აღარ არის"
```

✅ `STAT S` (ელოდება), `%CPU 0.0`, `RES` დაახლოებით 8 MiB; `kill`-ის შემდეგ პროცესი აღარ ჩანს.

💡 ინტერაქტიული `top` ეკრანს იკავებს (გამოსვლა `q`); `-b -n 1` ჩვეულებრივ ტექსტად ბეჭდავს.

🔴 `kill` აგზავნის `TERM`-ს. `kill -9` ბოლო საშუალებაა. `pkill sleep` ყველა `sleep`-ს გააჩერებს.

## Task 20: საკუთარი სერვისი

```bash
command -v sleep
sudo nano /etc/systemd/system/linux-practice.service
```

```ini
[Unit]
Description=Linux practice service

[Service]
Type=simple
User=<user>
ExecStart=/usr/bin/sleep 3600
Restart=no

[Install]
WantedBy=multi-user.target
```

## Task 21: გაშვება და შემოწმება

```bash
sudo systemctl daemon-reload && sudo systemctl start linux-practice.service
systemctl status linux-practice.service --no-pager
pid=$(systemctl show -p MainPID --value linux-practice.service); ps -p $pid -o pid,user,cmd
```

✅ `active (running)`, `MainPID` არანულოვანი, მფლობელი შენი მომხმარებელი.

## Task 22: stop, start, restart

```bash
s=linux-practice.service
sudo systemctl stop $s; systemctl is-active $s
sudo systemctl start $s; systemctl is-active $s; systemctl show -p MainPID --value $s
sudo systemctl restart $s; systemctl is-active $s; systemctl show -p MainPID --value $s
```

✅ `inactive`, `active`, `active` ახალი PID-ით.

## Task 23: enable და disable

```bash
sudo systemctl enable $s;  echo "enabled: $(systemctl is-enabled $s) | active: $(systemctl is-active $s)"
sudo systemctl disable $s; echo "enabled: $(systemctl is-enabled $s) | active: $(systemctl is-active $s)"
```

✅ `enable` ქმნის სიმბოლურ ბმულს `multi-user.target.wants`-ში, `disable` შლის. `active` არ იცვლება.

| ბრძანება | რას ცვლის |
|---|---|
| `start` / `stop` | ახლა მუშაობს თუ არა (`active`) |
| `enable` / `disable` | boot-ზე ჩაირთვება თუ არა (`enabled`) |

## Task 24: ლოგები

```bash
sudo journalctl -u linux-practice.service --since "10 min ago" --no-pager
sudo journalctl -u linux-practice.service -f        # სესია 1, გასვლა Ctrl+C
sudo systemctl stop linux-practice.service; sudo systemctl start linux-practice.service   # სესია 2
```

✅ სესია 1-ში გამოჩნდა `Stopping`, `Stopped`, `Started`. 💡 `-- No entries --` შეცდომა არ არის: ბოლო 10 წუთში ჩანაწერი არ იყო.

## Task 25: გაფუჭება და გამოსწორება

```mermaid
flowchart LR
    A["ასლი backups-ში"] --> B["არასწორი ExecStart"] --> C["daemon-reload, restart"] --> D["status: failed"] --> E["journalctl: მიზეზი"] --> F["აღდგენა ასლიდან"] --> G["status: running"]
```

```bash
cp /etc/systemd/system/linux-practice.service /srv/linux-practice/backups/linux-practice.service
sudo sed -i 's|^ExecStart=.*|ExecStart=/usr/bin/sleep-missing 3600|' /etc/systemd/system/linux-practice.service
sudo systemctl daemon-reload && sudo systemctl restart linux-practice.service
systemctl status linux-practice.service --no-pager
sudo journalctl -u linux-practice.service -n 10 --no-pager
sudo cp /srv/linux-practice/backups/linux-practice.service /etc/systemd/system/linux-practice.service
sudo systemctl daemon-reload && sudo systemctl restart linux-practice.service
```

✅ `failed`, `status=203/EXEC`, ლოგში `Unable to locate executable '/usr/bin/sleep-missing': No such file or directory`. აღდგენის შემდეგ `active (running)`.

💡 `status` ხაზებს კვეცს, `journalctl` სრულად აჩვენებს.
