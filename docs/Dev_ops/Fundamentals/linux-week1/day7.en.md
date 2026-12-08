# Day 7: transfer, checking, handover

## Task 37: transferring between two computers
**Both commands run on the client** (the client starts `scp`):
```bash
# on the client (the laptop prompt)
scp linuxlab:linux-week1/backups/week1-backup.tar.gz ~/linux-lab-notes/day7/
scp ~/linux-lab-notes/day7/week1-backup.tar.gz linuxlab:linux-week1/transfer/week1-backup-returned.tar.gz
# on the server (ssh linuxlab)
cd ~/linux-week1
tar -tzf transfer/week1-backup-returned.tar.gz | head -5
mkdir -p restore/returned
tar -xzf transfer/week1-backup-returned.tar.gz -C restore/returned
cat restore/returned/releases/v1/site/index.html
```
- ✅ The size is `2753` bytes on both sides; the archive is readable and its contents are correct.
- 💡 **In the first step** the source = the VM and the destination = the client. **In the second** it is the other way round. Both times we ran the command **from the client**.
- ⚠️ The extraction commands must be run **on the server** (the first time we ran them on the client and got `No such file or directory`).

## Task 38: reading an error
```bash
cd ~/linux-week1/playground
cd no-such-dir          # cd: no-such-dir: No such file or directory
cat no-such-file.txt    # cat: ...: No such file or directory
touch taken
mkdir taken             # mkdir: taken: File exists
# fixing
mkdir no-such-dir && cd no-such-dir && cd ..
echo "now exists" > no-such-file.txt && cat no-such-file.txt
mv taken taken.txt && mkdir taken
ls -ld taken taken.txt
```
- 💡 **The error tells you what does not exist or which name is taken.** We fixed **the environment** (created what was missing, or freed the name), not the command.

## Task 39: a full check (`checklist.txt`)
```bash
cd ~/linux-week1
ln -sfn releases/v2 current
> reports/checklist.txt
echo "documents total: $(find documents -type f | wc -l) (expected 30)" >> reports/checklist.txt
echo "unique IDs: $(grep -rh '^ID:' documents | sort | uniq | wc -l) (expected 30)" >> reports/checklist.txt
echo "dev/staging/prod docs: $(ls documents/dev | wc -l)/$(ls documents/staging | wc -l)/$(ls documents/prod | wc -l) (expected 10/10/10)" >> reports/checklist.txt
echo ".env files: $(find environments -name .env | wc -l) (expected 3)" >> reports/checklist.txt
echo "app.conf files: $(ls environments/*/config/app.conf | wc -l) (expected 3)" >> reports/checklist.txt
echo "errors.log lines: $(wc -l < reports/errors.log) (expected 15)" >> reports/checklist.txt
echo "prod-errors.log lines: $(wc -l < reports/prod-errors.log) (expected 5)" >> reports/checklist.txt
echo "world-writable (symlinks excluded): $(find . -not -type l -perm -o+w | wc -l) (expected 0)" >> reports/checklist.txt
echo "private.txt perms: $(stat -c %a playground/access/private.txt) (expected 600)" >> reports/checklist.txt
echo "current -> $(readlink current) (expected releases/v2)" >> reports/checklist.txt
echo "v1: $(cat releases/v1/VERSION.txt), v2: $(cat releases/v2/VERSION.txt)" >> reports/checklist.txt
cat reports/checklist.txt
```
- ⚠️ **Our first version showed `3`** (`find . -perm -o+w`), and those three were symbolic links (`current` and the `current` of the two extracted copies). Links always show `777`, and that means nothing. We excluded them with `-not -type l` and got `0`.
- 💡 **A file existing is not enough:** we must check **the count, the contents, the permissions and the links**. It was precisely the **comparison of "actual vs expected"** that exposed the false alarm.

## Task 40: handover (`HANDOVER.txt`)
In your own words, six parts: **the structure, the environments, finding a document, the current release, the backup, checking a restore** (2-3 lines each). For example, finding a document: `grep -r "DOC-017" documents`; the current release: `current -> releases/v2`, switching with `ln -sfn releases/v1 current`.
- 💡 **Teamwork:** a handover text lets a new person find everything just by reading it, without us.

## Task 41: the archive to submit
```bash
cd ~
tar -czf FIRSTNAME-LASTNAME-linux-week1.tar.gz linux-week1
mkdir verify-extract
tar -xzf FIRSTNAME-LASTNAME-linux-week1.tar.gz -C verify-extract
ls -la verify-extract/linux-week1                 # the hidden files show too
find verify-extract -name ".*" -type f | head     # the .env and .doc files
ls -l verify-extract/linux-week1/current          # the link is still a link
rm -r verify-extract
```
- ✅ The archive is **outside** `linux-week1`; `.ssh` is not included; the hidden files and `current -> releases/v2` came out.
- 💡 **We check the archive itself**, because a damaged or incomplete archive is worthless at submission.
- ⚠️ Replace the `FIRSTNAME-LASTNAME` template **with your own name** (we left it as it was at first and fixed it with `mv`).

## Task 42: the defence
See [Defence](defense.md).

---

**Previous:** [Day 6](day6.md) · **Next:** [Error catalogue](errors.md)
