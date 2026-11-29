# Task 11 — Automated Backup Script

## The script
Creating the script directly on the server.
Create a file named db_backup with the .sh extension in the home directory
```bash
nano ~/db_backup.sh
```
```bash
#!/bin/bash
# ============================================
# PostgreSQL Automated Backup Script
# Database: kutaisi_db
# ============================================

# --- Configuration ---
DB_NAME="kutaisi_db"
DB_USER="kapo"
BACKUP_DIR="/home/$USER/backups"
RETENTION_DAYS=7
DATE=$(date +%Y-%m-%d_%H-%M-%S)
BACKUP_FILE="${DB_NAME}_${DATE}"
LOG_FILE="${BACKUP_DIR}/backup.log"

# --- Colors ---
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

log() {
    echo -e "$1"
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $2" >> "$LOG_FILE"
}
```

```bash
# --- Create backup directory ---
mkdir -p "$BACKUP_DIR"

echo "=========================================="
echo " PostgreSQL Backup - ${DB_NAME}"
echo " $(date '+%Y-%m-%d %H:%M:%S')"
echo "=========================================="

# --- Step 1: Dump database ---
log "${YELLOW}[1/3]${NC} Creating the database dump..." "START: Dumping ${DB_NAME}"

pg_dump -U "$DB_USER" -h localhost "$DB_NAME" > "${BACKUP_DIR}/${BACKUP_FILE}.sql" 2>> "$LOG_FILE"

if [ $? -ne 0 ]; then
    log "${RED}[ERROR]${NC} The database dump could not be created!" "FAILED: pg_dump error"
    exit 1
fi
log "${GREEN}[OK]${NC}    The SQL dump is ready" "SUCCESS: SQL dump created"

# --- Step 2: Compress to tar.gz ---
log "${YELLOW}[2/3]${NC} Creating the tar.gz archive..." "START: Compressing"

tar -czf "${BACKUP_DIR}/${BACKUP_FILE}.tar.gz" -C "$BACKUP_DIR" "${BACKUP_FILE}.sql" 2>> "$LOG_FILE"

if [ $? -ne 0 ]; then
    log "${RED}[ERROR]${NC} The archive could not be created!" "FAILED: tar compression error"
    exit 1
fi

# Remove raw .sql file, keep only tar.gz
rm -f "${BACKUP_DIR}/${BACKUP_FILE}.sql"
FILESIZE=$(du -h "${BACKUP_DIR}/${BACKUP_FILE}.tar.gz" | cut -f1)
log "${GREEN}[OK]${NC}    The archive is ready (${FILESIZE})" "SUCCESS: ${BACKUP_FILE}.tar.gz (${FILESIZE})"

# --- Step 3: Delete old backups ---
log "${YELLOW}[3/3]${NC} Deleting old backups (${RETENTION_DAYS}+ days)..." "START: Cleanup"

DELETED=$(find "$BACKUP_DIR" -name "${DB_NAME}_*.tar.gz" -mtime +${RETENTION_DAYS} -print -delete | wc -l)
log "${GREEN}[OK]${NC}    ${DELETED} old file(s) deleted" "SUCCESS: Deleted ${DELETED} old backups"

# --- Summary ---
echo ""
echo "=========================================="
echo -e " ${GREEN}BACKUP COMPLETE${NC}"
echo " File: ${BACKUP_DIR}/${BACKUP_FILE}.tar.gz"
echo " Size: ${FILESIZE}"
echo "=========================================="
log "" "DONE: Backup completed successfully"
```
To make the script executable:
```bash
chmod +x ~/db_backup.sh
```

## Security
The pgpass file:
```bash
nano ~/.pgpass
```
The database user's password is written into this file:
localhost:5432:kutaisi_db:kapo:your_secure_password

This sets the file's permissions: only you (the owner) can read and write it, nobody else.
```bash
chmod 600 ~/.pgpass
```
!!! info 
    600 means:
    6 (owner) → read + write <br>
    0 (group) → nothing <br>
    0 (others) → nothing <br>

PostgreSQL requires this: if others can read the .pgpass file too, pg_dump refuses to use it, for security reasons. You can check:
```bash
ls -la ~/.pgpass
```
You will see: -rw------- — meaning only the owner has rw (read/write) rights.

## Running the script
```bash
~/db_backup.sh
```
```console
k@devserver:~$ nano ~/db_backup.sh
k@devserver:~$
k@devserver:~$ nano ~/db_backup.sh
k@devserver:~$ chmod +x ~/db_backup.sh
k@devserver:~$ nano ~/.pgpass
k@devserver:~$ chmod 600 ~/.pgpass
k@devserver:~$ ~/db_backup.sh
==========================================
 PostgreSQL Backup - kutaisi_db
 2026-02-10 17:57:56
==========================================
[1/3] Creating the database dump...
[OK]    The SQL dump is ready
[2/3] Creating the tar.gz archive...
[OK]    The archive is ready (4.0K)
[3/3] Deleting old backups (7+ days)...
[OK]    0 old file(s) deleted

==========================================
 BACKUP COMPLETE
 File: /home/k/backups/kutaisi_db_2026-02-10_17-57-56.tar.gz
 Size: 4.0K
==========================================
```

---

## The updated version: a simple script for `app_db`
A shorter script for Task 10's new database (`app_db`, `appuser`). Above there were many colours and log lines; here only the necessary part remains. <br>

### Diagram: the backup's path from the database to the archive
```mermaid
flowchart TD
    K["🔑 ~/.pgpass<br/>password (chmod 600)"] -.->|"authentication<br/>without a password prompt"| P
    P["🗄️ PostgreSQL<br/>app_db"] -->|"pg_dump -w"| Q["📄 app_db_TIMESTAMP.sql<br/>temporary file"]
    Q -->|"tar -czf"| T["📦 app_db_TIMESTAMP.tar.gz"]
    Q -->|"rm"| Z["🗑️ the .sql is deleted"]
    T --> B["📁 ~/backups/<br/>chmod 700: only you"]
```
**How to read it:** `pg_dump` turns the database into a text SQL file, and `tar` compresses it. The `.sql` file is only an intermediate step, so we delete it and only the `.tar.gz` remains. The password is not written in the script: `pg_dump` takes it from `~/.pgpass` (the dashed arrow), so the script does not stop at a password prompt and works from cron too. The `TIMESTAMP` in the file name keeps a new backup from overwriting an old one. <br>

### 1. The password in `~/.pgpass`
```bash
nano ~/.pgpass
```
The format is `host:port:database:user:password`, one line, without spaces: <br>
```text
localhost:5432:app_db:appuser:your_password
```
```bash
chmod 600 ~/.pgpass
```

### 2. The script
```bash
mkdir -p ~/scripts
```
```bash
nano ~/scripts/backup-db.sh
```
```bash
#!/usr/bin/env bash
# backup-db.sh — a backup of the PostgreSQL database in tar.gz format, with a timestamp
set -euo pipefail

DB_NAME="app_db"
DB_USER="appuser"
DB_HOST="localhost"
BACKUP_DIR="$HOME/backups"
TIMESTAMP=$(date +%Y-%m-%d_%H-%M-%S)
DUMP_FILE="${DB_NAME}_${TIMESTAMP}.sql"
ARCHIVE="${DB_NAME}_${TIMESTAMP}.tar.gz"

mkdir -p "$BACKUP_DIR"
chmod 700 "$BACKUP_DIR"

# 1. export the database to an SQL file (-w: never asks for a password, takes it from ~/.pgpass)
pg_dump -w -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" -f "$BACKUP_DIR/$DUMP_FILE"

# 2. compress into tar.gz
tar -czf "$BACKUP_DIR/$ARCHIVE" -C "$BACKUP_DIR" "$DUMP_FILE"

# 3. delete the temporary .sql file
rm "$BACKUP_DIR/$DUMP_FILE"

echo "Backup created: $BACKUP_DIR/$ARCHIVE"
```
```bash
chmod +x ~/scripts/backup-db.sh
```

| Part | What it is for |
|--------|--------------|
| `set -euo pipefail` | the script stops at the first error and does not carry on in a half-broken state |
| `pg_dump -w` | exports the database to an SQL file without asking for a password (nobody could type it in cron) |
| `tar -czf` | compresses the SQL file into a `.tar.gz` |
| `rm` | deletes the temporary `.sql` file; only the archive remains |
| `$TIMESTAMP` | the date and time in the file name, so that a new backup does not overwrite the old one |
| `chmod 700` | only you can read the backups |

### 3. Running it and the result
```bash
~/scripts/backup-db.sh
```
```console
Backup created: /home/k/backups/app_db_2026-11-10_08-57-52.tar.gz
Backup created: /home/k/backups/app_db_2026-11-10_08-58-03.tar.gz
```
(The result of running it twice. The names differ because of the timestamp.) <br>
```bash
ls -lh ~/backups/
```
```console
total 8.0K
-rw-rw-r-- 1 k k 1.1K Nov 10 08:57 app_db_2026-11-10_08-57-52.tar.gz
-rw-rw-r-- 1 k k 1.1K Nov 10 08:58 app_db_2026-11-10_08-58-03.tar.gz
```

### 4. Checking the contents
Without extracting the archive, we show the description of the `users` table in the SQL: <br>
```bash
tar -xzOf "$(ls -t ~/backups/*.tar.gz | head -1)" | grep -A6 "CREATE TABLE public.users"
```
```console
CREATE TABLE public.users (
    id integer NOT NULL,
    name character varying(100) NOT NULL,
    email character varying(150) NOT NULL,
    created_at timestamp without time zone DEFAULT now()
);
```
The table structure is in the backup, i.e. the archive really contains the database. <br>

### Error: `fe_sendauth: no password supplied`
```console
pg_dump: error: connection to server at "localhost" (127.0.0.1), port 5432 failed: fe_sendauth: no password supplied
```
This means that `pg_dump` could not get the password from `~/.pgpass`. The usual causes are: <br>

- the file is empty, or the line does not match: the database (`app_db`) and user (`appuser`) names must be exactly the same as in the script
- an extra space or a line break in the format
- the file does not have `chmod 600`

After fixing it (`nano ~/.pgpass`, `chmod 600 ~/.pgpass`) the script ran normally.
