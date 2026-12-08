# Day 5: configuration and permissions

## Task 25: `app.conf`
```bash
cd ~/linux-week1/environments
cat > dev/config/app.conf <<'EOF'
APP_NAME=demo-shop
APP_ENV=dev
LOG_LEVEL=DEBUG
PORT=8081
EOF
# staging: APP_ENV=staging, LOG_LEVEL=INFO, PORT=8082;  prod: APP_ENV=prod, LOG_LEVEL=INFO, PORT=8083
cat */config/app.conf
```
- 💡 **Writing a port in a file does not mean a program is running on that port:** the file is just text. The program has to be started separately and has to read this file itself.

## Task 26: only the necessary changes
```bash
cd ~/linux-week1
mkdir -p backups/config-before/{dev,staging,prod}
cp environments/dev/config/app.conf     backups/config-before/dev/
cp environments/staging/config/app.conf backups/config-before/staging/
cp environments/prod/config/app.conf    backups/config-before/prod/
sed -i 's/^PORT=.*/PORT=9090/'                 environments/dev/config/app.conf
sed -i 's/^APP_NAME=.*/APP_NAME=demo-shop-stg/' environments/staging/config/app.conf
sed -i 's/^LOG_LEVEL=.*/LOG_LEVEL=DEBUG/'       environments/prod/config/app.conf
grep -H "PORT" backups/config-before/dev/app.conf environments/dev/config/app.conf   # old/new
sed -i 's/^LOG_LEVEL=.*/LOG_LEVEL=INFO/' environments/prod/config/app.conf            # prod back
```
- 🔴 `sed -i 's/old/new/'` changes the text **in place**; `^PORT=.*` means "a line that starts with PORT=".
- 💡 We keep the old version **so that we can roll back**. We do not change all three files the same way: each environment has its own role, and a change in dev must not affect prod.

## Task 27: setting permissions
```bash
cd ~/linux-week1/playground && mkdir access && cd access
touch public.txt team.txt private.txt
chmod 644 public.txt     # rw-r--r--
chmod 640 team.txt       # rw-r-----
chmod 600 private.txt    # rw-------
ls -l
```
- ⚠️ The default permission was `-rw-rw-r--`: the group could write and others could read: too much for `private.txt`.
- 🔴 **Owner** (the creator of the file), **group** (the members of that group), **others** (everyone else); for the `r`, `w`, `x` table see 2.5.

## Task 28: a write error
```bash
touch locked.txt
chmod 400 locked.txt            # r--------
echo "text" >> locked.txt       # bash: locked.txt: Permission denied
chmod 600 locked.txt
echo "text" >> locked.txt; cat locked.txt
```
- 💡 **How I knew the cause was a permission:** the message is `Permission denied`, not `No such file or directory`, and `ls -l` shows that the file **exists** (`-r--------`, no `w`).

## Task 29: entering a directory
```bash
cd ~/linux-week1/playground
mkdir secret-dir && echo "hello" > secret-dir/file.txt
chmod 600 secret-dir            # rw- : no x
ls secret-dir                   # the names are visible (it has r)
cd secret-dir                   # Permission denied (x is missing)
cat secret-dir/file.txt         # Permission denied
chmod 700 secret-dir            # x is back
cd secret-dir && cat file.txt
```
- 🔴 On a directory: `r` = see the names, `w` = create/delete inside, `x` = **enter**. On a file, `x` = execute.

## Task 30: a security check
```bash
cd ~/linux-week1
ls -lR playground/access
find . -not -type l -perm -o+w     # files/directories writable by everyone: should be empty
```
- ⚠️ A plain `find . -perm -o+w` returns the symbolic links (`current`), because links always show `777`: a false alarm (see Task 39).
- 💡 `777` gives everyone the right to delete and change: any user could damage the data. The right rule is **only the necessary permission**.

---

**Previous:** [Day 4](day4.md) · **Next:** [Day 6](day6.md)
