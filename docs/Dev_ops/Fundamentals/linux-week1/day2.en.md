# Day 2: directories, files, paths

## Task 07: three environments
```bash
cd ~/linux-week1
mkdir -p environments/{dev,staging,prod}/{app,config,logs}
mkdir -p incoming documents backups restore releases reports transfer playground
ls -R | head -40
```
- ✅ `ls -R` shows the 3×3 environment directories and, separately, eight directories.
- 💡 **Explanation:** *dev* = development and experiments; *staging* = a rehearsal of prod (with the same structure) for testing; *prod* = the real working environment. **We keep them separate** so that an experiment cannot harm the real service; the **configuration** is also different, and **access** is only for those who need it.

## Task 08: navigation and paths
```bash
cd ~/linux-week1/environments/dev && cat ../../hello.txt   # relative
cd /tmp && cat ~/linux-week1/hello.txt                       # absolute (~ is expanded)
cd ~ && cat linux-week1/hello.txt                            # relative from home
```
In `reports/paths.txt`, 5 absolute + 5 relative paths, each with its starting directory:
```
/home/<user>/linux-week1/hello.txt
~/linux-week1/environments/dev:   ../../hello.txt
```
- 🔴 An **absolute** path starts with `/` and works **from anywhere**. A **relative** path is computed **from the current directory** (`..` up, `./` here).
- 💡 `../../hello.txt` works only from `environments/dev`; from `/tmp` it will not work.

## Task 09: files with content
```bash
cd ~/linux-week1/environments/dev/app
cat > info.txt <<'EOF'
Environment: dev
Name: demo-shop
Owner: team-a
Purpose: testing new features
Status: unstable
EOF
echo "1.0.0-dev" > version.txt
echo "dev-team@example.com" > contacts.txt
```
The same for staging and prod, **with other versions** (`1.4.0-rc`, `1.3.2`) and made-up contacts.
- ✅ `cat environments/*/app/version.txt` shows three different versions.
- 💡 `touch` creates an **empty** file (size 0). `echo "text" > f` creates a file and **writes the text** into it. `echo` prints; `>` does the writing.

## Task 10: hidden files (`.env`)
```bash
cat > ~/linux-week1/environments/dev/config/.env <<'EOF'
ENV_NAME=dev
APP_NAME=demo-shop
DB_HOST=db-dev.example
CACHE_TTL=60
FEATURE_X=on
EOF
ls  ~/linux-week1/environments/dev/config      # not shown
ls -a ~/linux-week1/environments/dev/config    # shown
```
- 🔴 A name starting with a dot **hides** the file **from a plain `ls`**. This **is not protection**: `ls -a` or `cat .env` shows it to anyone. Real protection is **permissions**.

## Task 11: names that confuse us
```bash
cd ~/linux-week1/playground
echo "lowercase" > report.txt
echo "uppercase R" > Report.txt
echo "with space" > "final report.txt"
mkdir dirA dirB
echo "notes in A" > dirA/notes.txt
echo "notes in B" > dirB/notes.txt
cat report.txt; cat Report.txt; cat "final report.txt"
```
- 🔴 **Case:** `report.txt` and `Report.txt` are **different** files. **Spaces:** without quotes (or `\ `) the shell sees two names. **The full path:** `notes.txt` is in two directories, so the path decides which one we mean.

## Task 12: a working copy
```bash
cd ~/linux-week1
cp -r environments backups/initial-environments
echo "Status: updated" >> environments/dev/app/info.txt
cat backups/initial-environments/dev/app/info.txt     # old
cat environments/dev/app/info.txt                      # new
cat environments/staging/app/info.txt                  # unchanged
ls -a backups/initial-environments/dev/config          # .env is in the copy too
```
- ✅ The copy has the old text, the working one the new text, the other environments are unchanged; `.env` is in the copy as well.
- 💡 `cp` creates **a new, independent copy** (with its own contents on disk), so changing the original does not affect the copy. (A link, by contrast, **points to** the original. See Task 32.)

---

**Previous:** [Day 1](day1.md) · **Next:** [Day 3](day3.md)
