# Day 4: logs

```mermaid
flowchart LR
    L["app.log<br>(31 lines)"] --> A["awk<br>level filter"]
    A --> E["errors.log<br>(15)"]
    L --> B["awk '{print $4}'"] --> S["sort"] --> U["uniq"] --> SV["services.txt<br>(api, db)"]
```

The log format: `time LEVEL environment service message` (fields separated by spaces, `_` inside the message):
```
2026-11-22T10:00:03 WARN dev db request_3_processed
```

## Task 19: teaching logs
```bash
cd ~/linux-week1/environments
for env in dev staging prod; do
  for i in $(seq 1 30); do
    s=$(printf "%02d" $i)
    case $((i % 6)) in 0) lvl=ERROR;; 3) lvl=WARN;; *) lvl=INFO;; esac
    case $((i % 2)) in 0) svc=api;; 1) svc=db;; esac
    echo "2026-11-22T10:00:$s $lvl $env $svc request_${i}_processed"
  done > $env/logs/app.log
  echo "2026-11-22T10:01:00 INFO $env api ERROR_codes_checked_none_found" >> $env/logs/app.log
done
wc -l */logs/app.log          # 31 each
grep -c ERROR dev/logs/app.log  # 6, but only 5 are real ERROR level
```
- 💡 **The fields when looking for a problem:** *time* = when; *level* = how serious (INFO/WARN/ERROR); *environment* = dev/staging/prod; *service* = which component; *message* = what happened.
- ⚠️ The message of one INFO line contains the word `ERROR` on purpose: this is the trap for Task 21.

## Task 20: viewing
```bash
head -5 dev/logs/app.log
tail -5 dev/logs/app.log
less dev/logs/app.log         # /request_17_ to search, q to quit
wc -l dev/logs/app.log staging/logs/app.log prod/logs/app.log   # 31, 31, 31, total 93
```
- 💡 **Part of it** (`head`, `tail`): a large file where only the start/end interests us. **All of it** (`cat`, `less`): a small file, or for detailed context.

## Task 21: the real errors
```bash
cd ~/linux-week1
awk '$2=="ERROR"' environments/dev/logs/app.log environments/staging/logs/app.log environments/prod/logs/app.log > reports/errors.log
awk '$2=="ERROR"' environments/prod/logs/app.log > reports/prod-errors.log
wc -l reports/errors.log reports/prod-errors.log       # 15 and 5
grep -c " INFO " reports/errors.log                     # 0
```
- 🔴 `$2=="ERROR"` checks the **level** (the second field). A plain `grep ERROR` would also catch the INFO line, because its message contains `ERROR`.

## Task 22: statistics
```bash
L="environments/dev/logs/app.log environments/staging/logs/app.log environments/prod/logs/app.log"
echo "== Level counts ==" > reports/log-summary.txt
awk '{c[$2]++} END{for(l in c) print l, c[l]}' $L >> reports/log-summary.txt
echo "== ERROR per environment ==" >> reports/log-summary.txt
awk '$2=="ERROR"{c[$3]++} END{for(e in c) print e, c[e]}' $L >> reports/log-summary.txt
echo "== ERROR time and service ==" >> reports/log-summary.txt
awk '$2=="ERROR"{print $1, $4}' $L >> reports/log-summary.txt
```
- ✅ In our lab: INFO 63 + WARN 15 + ERROR 15 = **93** = the total number of lines in the three files. 5 ERRORs in each environment.
- 💡 We count **only the three original `app.log` files**: the `reports` files are copies of the same entries and would be counted twice.

## Task 23: filtering and sorting
```bash
awk '{print $4}' $L | sort | uniq > reports/services.txt        # api, db
awk '$2=="WARN" || $2=="ERROR"' $L > reports/warn-error.log     # 30 lines
```
- 🔴 `|` passes one command's **output** to another as its **input**: `awk` extracts the field, `sort` sorts, `uniq` removes duplicates.

## Task 24: watching a log live
```bash
# session A
cd ~/linux-week1/playground
echo "start" > live.log
tail -f live.log
# session B
cd ~/linux-week1/playground
echo "line 1" >> live.log      # ... line 5
# session A: Ctrl+C, then
cat live.log                   # start + 5 lines
```
| Action | What it does |
|---|---|
| `>>` | appends to the end, the old content stays |
| `>` | overwrites, the old content is lost |
| `Ctrl+C` | stops `tail`; **the file is unchanged** |

---

**Previous:** [Day 3](day3.md) · **Next:** [Day 5](day5.md)
