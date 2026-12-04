# ბლოკი B: უფლებები და მომხმარებლები (7-16)

## უფლებები

🔴 სამი რიცხვი: მფლობელი, ჯგუფი, სხვები. `r`=4, `w`=2, `x`=1. Linux ამოწმებს მხოლოდ **პირველ შესაბამის** კატეგორიას.

## Task 07: public და private

```bash
cd /srv/linux-practice/files && echo "public info" > public.txt && echo "private info" > private.txt
chmod 644 public.txt && chmod 600 private.txt && ls -l public.txt private.txt
```

✅ `-rw-r--r--` და `-rw-------`.

## Task 08: ჩაწერის უფლების მოხსნა

```bash
echo "first" > write-test.txt && chmod u-w write-test.txt && ls -l write-test.txt
echo "second" >> write-test.txt          # Permission denied
chmod u+w write-test.txt && echo "second" >> write-test.txt && cat write-test.txt
```

💡 ფაილი იყო `-r--rw-r--`: ჯგუფს წერა ჰქონდა, მფლობელს მაინც აეკრძალა.

✅ შეტყობინება `Permission denied`-ია და არა `No such file`: მიზეზი უფლებაა.

## Task 09: დირექტორია x-ის გარეშე

```bash
mkdir dir-test && echo "inside" > dir-test/note.txt
chmod 600 dir-test && cat dir-test/note.txt     # Permission denied
chmod 700 dir-test && cat dir-test/note.txt     # inside
```

🔴 დირექტორიაზე `x` = შიგნით გავლა.

## Task 10: სამი მომხმარებელი

```bash
for u in labuser1 labuser2 labguest; do sudo useradd -m -s /bin/bash "$u"; done
ls -ld /home/labuser1 /home/labuser2 /home/labguest
```

💡 `sudo` ჯგუფში არ ვამატებთ. პაროლი არ გვჭირდება, სესიას `sudo -iu`-თი ვხსნით.

## Task 11: UID, ჯგუფები, home, shell

```bash
for u in labuser1 labuser2 labguest; do id "$u"; getent passwd "$u"; done
```

`getent passwd`-ის ველები: სახელი : x : UID : GID : კომენტარი : home : shell.

## Task 12: labteam

```bash
sudo groupadd labteam && sudo usermod -aG labteam labuser1 && sudo usermod -aG labteam labuser2
getent group labteam; id labuser1; id labuser2; id labguest
```

🔴 `-aG` ამატებს. მხოლოდ `-G` სხვა დამატებით ჯგუფებს წაშლის.

## Task 13: საერთო საქაღალდე

```bash
sudo chgrp labteam /srv/linux-practice/shared && sudo chmod 770 /srv/linux-practice/shared
ls -ld /srv/linux-practice /srv/linux-practice/shared
```

```mermaid
flowchart TD
    P["/srv/linux-practice<br>root root, 755<br>ყველა გაივლის"] --> S["shared<br>root labteam, 770"]
    S --> M["labuser1, labuser2<br>შედიან და ქმნიან"]
    S -. "აკრძალულია" .- G["labguest"]
```

## Task 14: team.txt

```bash
sudo -iu labuser1
cd /srv/linux-practice/shared && echo "line from labuser1" > team.txt && chgrp labteam team.txt && chmod 660 team.txt
exit
sudo -iu labuser2
cd /srv/linux-practice/shared && cat team.txt && echo "line from labuser2" >> team.txt && cat team.txt
exit
```

✅ `-rw-rw---- labuser1 labteam`, ორივე ხაზი ჩანს. 🔴 ჯგუფის წევრობა ახალ სესიაში მოქმედებს.

## Task 15: უცხო მომხმარებელი

```bash
sudo -iu labguest
cd /srv/linux-practice/shared; cat /srv/linux-practice/shared/team.txt
exit
```

✅ ორივეზე `Permission denied`.

## Task 16: მფლობელი წერს, ჯგუფი კითხულობს

```bash
cd /srv/linux-practice && sudo touch shared/owner-test.txt
sudo chown labuser2:labteam shared/owner-test.txt && sudo chmod 640 shared/owner-test.txt && sudo ls -l shared
```

✅ `labuser2` წერს. `labuser1` კითხულობს, ხოლო წერისას `Permission denied`: `640`-ში ჯგუფს მხოლოდ `r` აქვს.
