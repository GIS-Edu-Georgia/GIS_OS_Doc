# Day 3: sorting and searching many files

## Task 13: mixed-up documents (30 of them)
```bash
cd ~/linux-week1/incoming
mkdir a b c
for i in $(seq 1 30); do
  n=$(printf "%03d" $i)
  case $(( (i-1) % 3 )) in 0) env=dev;; 1) env=staging;; 2) env=prod;; esac
  case $(( (i-1) / 10 )) in 0) d=a;; 1) d=b;; 2) d=c;; esac
  printf "ID: DOC-%s\nEnvironment: %s\nDescription: sample document %s about %s service\n" "$n" "$env" "$n" "$env" > "$d/doc$n.txt"
done
# hidden names, and identical names in different directories:
mv a/doc001.txt a/.doc001.txt; mv b/doc011.txt b/.doc011.txt; mv c/doc021.txt c/.doc021.txt
mv a/doc002.txt a/report.txt;  mv b/doc012.txt b/report.txt;  mv c/doc022.txt c/report.txt
```
How the loop works: `seq 1 30` gives the numbers; `printf "%03d"` pads them with zeros (`001`); `case ... % 3` distributes the environments (10 each); `/ 10` distributes the directories; `printf ... >` writes a three-line file.
- ✅ 10 files in each of the three directories, three hidden ones, three `report.txt` files **with different contents**.
- 💡 **We do not trust the file name:** `report.txt` in three places is three different documents. The ID and the environment are **in the contents**.

## Task 14: an inventory
```bash
cd ~/linux-week1
find incoming -type f | sort | while read f; do
  echo "$(sed -n 1p "$f") | $(sed -n 2p "$f") | $f"
done > reports/inventory.txt
wc -l reports/inventory.txt                         # 30
grep -rh "^ID:" incoming | sort | uniq -d           # empty = no duplicates
find incoming -name ".*" -type f                     # hidden: 3
cp -r incoming backups/initial-incoming
```
- ✅ `30` lines; the list of duplicates is empty; the three hidden files are found and are in the inventory.
- 💡 `find -type f` counts every file, the hidden ones too. We double-checked: count = 30, `find -name ".*"` = 3, `uniq -d` = empty.

## Task 15: sorting
```bash
cd ~/linux-week1
mkdir documents/dev documents/staging documents/prod
> reports/document-map.txt
find incoming -type f | sort | while read f; do
  id=$(sed -n 1p "$f" | cut -d' ' -f2)
  env=$(sed -n 2p "$f" | cut -d' ' -f2)
  echo "$id: $f -> documents/$env/$id.txt" >> reports/document-map.txt
  mv -n "$f" "documents/$env/$id.txt"
done
ls documents/dev | wc -l          # 10 (the same for staging, prod)
find incoming -type f | wc -l     # 0
wc -l reports/document-map.txt    # 30
```
- 💡 **Avoiding overwrites:** the new name is built from the **unique ID** (from the contents), and `mv -n` does not overwrite an existing file. We **wrote to the map first**, then moved.

## Task 16: searching
```bash
cd ~/linux-week1
find . -type d | head          # directories
find . -type f | head          # files
find . -name ".*" -type f      # hidden files
find . -name "*.txt" | head    # by extension
grep -r "DOC-017" documents                     # by contents: the ID
grep -rl "Environment: prod" documents | head   # by environment
grep -rl "staging service" documents | head     # by a word in the description
```
- 🔴 `find` searches **names**, `grep` searches **contents**. Result: `documents/staging/DOC-017.txt:ID: DOC-017`.

## Task 17: copying and moving
```bash
cd ~/linux-week1/playground && mkdir ext-test && cd ext-test
touch a.txt b.txt c.TXT d.TXT e.log f.log
mkdir copy-here moved-logs
cp *.txt copy-here/
mv *.log moved-logs/
ls . copy-here moved-logs
```
| File | Where it ends up | Why |
|---|---|---|
| `a.txt`, `b.txt` | in the old place **and** in `copy-here` | `cp` leaves the original |
| `e.log`, `f.log` | only in `moved-logs` | `mv` removes them from the source |
| `c.TXT`, `d.TXT` | only in the old place | `*.txt` is case-sensitive |

## Task 18: deleting
```bash
cd ~/linux-week1
find incoming                              # only empty subdirectories
rmdir incoming/a incoming/b incoming/c     # incoming remains
cd playground
mkdir emptydir fulldir && touch fulldir/x.txt
rmdir emptydir                              # fine
rmdir fulldir                               # error: Directory not empty
cp -r fulldir ~/linux-week1/backups/fulldir-copy
rm -r fulldir                               # after making the copy
```
- 🔴 **Before deleting:** `pwd`, `ls`/`find`, is it empty or not; for anything important, **make a copy first**. **Deleting in the terminal is final:** there is no recycle bin. `rmdir` refuses a non-empty directory, and that is a safeguard.

---

**Previous:** [Day 2](day2.md) · **Next:** [Day 4](day4.md)
