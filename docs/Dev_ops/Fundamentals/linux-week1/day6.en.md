# Day 6: releases, links, backup

```mermaid
flowchart LR
    C["current<br>(symbolic link)"] -- "now" --> V2["releases/v2<br>VERSION=2.0.0"]
    C -. "after switching" .-> V1["releases/v1<br>VERSION=1.0.0"]
```

## Task 31: two versions
```bash
cd ~/linux-week1
mkdir -p releases/v1/site releases/v2/site
echo "1.0.0" > releases/v1/VERSION.txt
echo "<h1>Demo Shop 1.0.0</h1>" > releases/v1/site/index.html
echo "2.0.0" > releases/v2/VERSION.txt
echo "<h1>Demo Shop 2.0.0 - new design</h1>" > releases/v2/site/index.html
```
- 💡 We keep the old version **so that we can roll back**. Overwriting it directly would lose it for good.

## Task 32: the current release (a symbolic link)
```bash
ln -s releases/v1 current
ls -l current                                  # current -> releases/v1
cat current/VERSION.txt current/site/index.html
ln -sfn releases/v2 current                    # switch
ln -sfn releases/v1 current                    # back
```
- 🔴 A **symbolic link** is a pointer to another file/directory. In `ls -l` it starts with `l` and shows `current -> releases/v1`. A **relative target** (`releases/v1`) is counted from the link's location.
- 💡 A link differs from a copy: it **points to** the original and does not create a new file. When switching, **we change only the target**; the release files are unchanged.

## Task 33: a broken link
```bash
ln -sfn releases/v9 current
cat current/VERSION.txt          # No such file or directory
ls releases                      # v1 v2 : the real releases are intact
ln -sfn releases/v1 current      # fix
```
- 💡 The existence of a link **does not prove that its target exists**: a link is just a path and does not check.

## Task 34: an archive
```bash
cd ~/linux-week1
tar -czf backups/week1-backup.tar.gz environments documents releases current
ls -l backups/week1-backup.tar.gz
tar -tzf backups/week1-backup.tar.gz | head
tar -tvzf backups/week1-backup.tar.gz | grep current     # l... current -> releases/v1
```
- 🔴 `-c` create, `-z` gzip, `-f` file; `-t` list the contents **without extracting**; `-x` extract.
- 💡 **What we saved:** `environments` (with the `.env` files), `documents`, `releases`, `current` (as a link). **What we left out:** `backups` (an archive must not contain itself), `incoming`, `reports`, `playground`: they are working/temporary files.

## Task 35: restoring
```bash
cd ~/linux-week1
mkdir -p restore/test
tar -xzf backups/week1-backup.tar.gz -C restore/test
ls -la restore/test; ls -l restore/test/current
sha256sum releases/v1/site/index.html > playground/index.sha256
rm releases/v1/site/index.html
tar -xzf backups/week1-backup.tar.gz releases/v1/site/index.html    # only this file
sha256sum -c playground/index.sha256                                 # ...: OK
```
- 💡 **The proof:** before deleting, we recorded the file's checksum, and after restoring `sha256sum -c` printed `OK`: the contents are the same **byte for byte**. `tar -x` extracts only the one file and does not touch the rest.

## Task 36: compressing a single file
```bash
cd ~/linux-week1 && mkdir -p playground/compress-test
cp environments/dev/logs/app.log playground/compress-test/app-copy.log
cd playground/compress-test
gzip -k app-copy.log            # creates app-copy.log.gz; the original remains
ls -l                            # compare the sizes
rm app-copy.log && gunzip app-copy.log.gz
cmp app-copy.log ~/linux-week1/environments/dev/logs/app.log && echo SAME
```
- 💡 **Compression** makes a file smaller (`gzip`); an **archive** combines many files into one (`tar`); a **backup** is a protected copy in another place from which you can restore. Compressing a single file is not a copy.

---

**Previous:** [Day 5](day5.md) · **Next:** [Day 7](day7.md)
