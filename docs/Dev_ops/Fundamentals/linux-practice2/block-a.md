# ბლოკი A: საქაღალდე, nano, vim (1-6)

## Task 01: სასწავლო საქაღალდე

```bash
sudo mkdir -p /srv/linux-practice/{files,shared,backups}
sudo chown "$USER":"$USER" /srv/linux-practice/files /srv/linux-practice/backups
ls -ld /srv/linux-practice /srv/linux-practice/*
```

💡 `/srv` სისტემური ადგილია, ამიტომ `sudo` გვჭირდება. `chown` მხოლოდ `files` და `backups` საქაღალდეებს გადმოგვცემს.

✅ მშობელი და `shared` `root`-ისაა, `files` და `backups` შენი.

## Task 02: nano

```bash
nano /srv/linux-practice/files/app.conf
```

ჩაწერე `APP_NAME=shop`, `APP_ENV=dev`, `PORT=8080`. შენახვა `Ctrl+O`, `Enter`; გამოსვლა `Ctrl+X`. თავიდან გახსენი.

## Task 03: vim-ით შეცვლა

| მოქმედება | კლავიში |
|---|---|
| სიტყვის შეცვლა | `cw`, ახალი ტექსტი, `Esc` |
| ბოლოს ახალი ხაზი | `G`, `o` |
| შენახვა და გამოსვლა | `:wq` |

პორტი `9090` გავხადეთ და დავამატეთ `LOG_LEVEL=DEBUG`, `OWNER=training`. ✅ `cat -n` აჩვენებს 5 ხაზს.

⚠️ ჩვენთან მე-4 ხაზში `Go LOG_LEVEL=DEBUG` ჩაიწერა: `Esc` არ დავაჭირეთ და ბრძანებები `G`, `o` ტექსტად აიკრიფა. გასწორება: `Esc`, `4G`, `0`, `dw`, `:wq`.

## Task 04: წაშლა და გაუქმება

`5G` (ხაზზე გადასვლა), `dd` (ხაზის წაშლა), `u` (გაუქმება), `:q`. 🔴 `dd` შლის, `u` აბრუნებს.

## Task 05: ყველა სიტყვის შეცვლა

`files/notes.txt`-ში 15 ხაზი, `test` ხუთ ადგილას.

```text
:%s/test//gn            # მხოლოდ დათვლა
:%s/test/production/g   # შეცვლა
:wq
```

```bash
f=/srv/linux-practice/files/notes.txt; wc -l $f; grep -c test $f; grep -c production $f
```

✅ `15`, `0`, `5`. ⚠️ პირველ ცდაზე ისევ `5` და `0` გამოვიდა: ჩანაცვლება არ შენახულა. შემოწმებამ გამოაჩინა.

## Task 06: გამოსვლა შენახვის გარეშე

```bash
cp /srv/linux-practice/files/app.conf /srv/linux-practice/backups/app.conf
vim /srv/linux-practice/files/app.conf     # შეცვალე და გადი :q!
diff /srv/linux-practice/files/app.conf /srv/linux-practice/backups/app.conf && echo "ერთნაირია"
```

⚠️ პირველ ცდაზე ცვლილება შეინახა და `diff`-მა აჩვენა `6d5` და `< shop=broken`. აღვადგინეთ ასლიდან `cp`-ით და `:q!`-ით გავიმეორეთ.

🔴 `:wq` ინახავს, `:q!` ცვლილებას აგდებს.
