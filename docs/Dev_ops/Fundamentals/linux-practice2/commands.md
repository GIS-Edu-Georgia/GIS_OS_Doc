# ბრძანებების ცნობარი

| ბრძანება | რას აკეთებს |
|---|---|
| `mkdir -p` | საქაღალდეს ქმნის მშობლებიანად |
| `chown user:group` | მფლობელს და ჯგუფს ცვლის |
| `chgrp group` | მხოლოდ ჯგუფს ცვლის |
| `chmod 640`, `chmod u-w` | უფლებებს ცვლის |
| `nano`, `vim` | ტექსტის რედაქტორები |
| `diff a b` | ორი ფაილის განსხვავება |
| `useradd -m -s /bin/bash` | მომხმარებელი home-ით და shell-ით |
| `groupadd`, `usermod -aG` | ჯგუფის შექმნა, წევრის **დამატება** |
| `id`, `getent passwd` | UID, ჯგუფები, home, shell |
| `sudo -iu user` | ახალი სესია სხვა მომხმარებლით |
| `sleep 600 &`, `jobs -l` | ფონური პროცესი |
| `ps`, `top`, `kill PID` | პროცესის ნახვა და გაჩერება |
| `systemctl daemon-reload` | unit ფაილების თავიდან წაკითხვა |
| `systemctl start/stop/restart` | სერვისის მართვა ახლა |
| `systemctl enable/disable` | boot-ზე გაშვების მართვა |
| `journalctl -u NAME` | სერვისის ლოგები (`-f` ცოცხლად, `--since`, `-n`) |
| `ip -br -4 addr`, `ip route` | IP მისამართები და მარშრუტი |
| `ping -c 4` | ოთხი მოთხოვნა |
| `resolvectl query`, `getent ahosts` | DNS ძებნა |
| `ss -tlnp`, `ss -tn` | მოსმენადი პორტები, კავშირები |
| `tar -czf / -tzf / -xzf` | არქივის შექმნა, ნახვა, ამოღება |
