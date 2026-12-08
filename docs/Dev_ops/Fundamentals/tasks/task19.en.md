# Task 19 — Deployment Script


Creating the script:
```bash
nano ~/docker-app/deploy.sh
```

```bash
#!/bin/bash
set -euo pipefail

# ==============================
# CONFIG
# ==============================

APP_DIR="$HOME/docker-app"
LOG_FILE="$APP_DIR/deploy.log"

DATE=$(date "+%Y-%m-%d %H:%M:%S")

# Colors
RED="\033[0;31m"
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
NC="\033[0m"

# ==============================
# FUNCTIONS
# ==============================

log() {
    local msg="$1"
    local file_msg="$2"

    echo -e "[$DATE] $msg"
    echo "[$DATE] $file_msg" >> "$LOG_FILE"
}

fail() {
    log "${RED}[ERROR]${NC} $1" "FAILED: $1"
    exit 1
}

# ==============================
# START
# ==============================

mkdir -p "$APP_DIR"
touch "$LOG_FILE"

cd "$APP_DIR" || fail "could not enter APP_DIR"

log "${YELLOW}=== DEPLOY STARTED ===${NC}" "DEPLOY START"

# ==============================
# STEP 1: GIT PULL
# ==============================

log "${YELLOW}[1/4]${NC} Git pull..." "START: git pull"

if git remote | grep -q .; then
    git pull >> "$LOG_FILE" 2>&1 || fail "git pull failed"
else
    log "${YELLOW}[SKIP]${NC} There is no git remote" "SKIP: no remote"
fi

log "${GREEN}[OK]${NC} The code is up to date" "SUCCESS: git pull"

# ==============================
# STEP 2: STOP CONTAINERS
# ==============================

log "${YELLOW}[2/4]${NC} Containers stopping..." "START: docker down"

docker compose down >> "$LOG_FILE" 2>&1 || fail "docker down failed"

log "${GREEN}[OK]${NC} Stopped" "SUCCESS: containers stopped"

# ==============================
# STEP 3: BUILD / PULL
# ==============================

log "${YELLOW}[3/4]${NC} Pull & Build..." "START: build"

docker compose pull >> "$LOG_FILE" 2>&1 || fail "docker pull failed"
docker compose build --no-cache >> "$LOG_FILE" 2>&1 || fail "docker build failed"

log "${GREEN}[OK]${NC} Build finished" "SUCCESS: build complete"

# ==============================
# STEP 4: START
# ==============================

log "${YELLOW}[4/4]${NC} Starting containers..." "START: docker up"

docker compose up -d >> "$LOG_FILE" 2>&1 || fail "docker up failed"

log "${GREEN}[OK]${NC} Started" "SUCCESS: containers started"

# ==============================
# STATUS
# ==============================

echo ""
echo "=========================================="
echo " Container Status"
echo "=========================================="
docker compose ps
echo ""

# ==============================
# DONE
# ==============================

log "${GREEN}=== DEPLOY FINISHED ===${NC}" "DEPLOY SUCCESS"

echo "=========================================="
echo -e " ${GREEN}DEPLOY COMPLETE${NC} — $DATE"
echo "=========================================="

```
## The script's main elements

### `set -euo pipefail`

| Flag | Purpose |
|-------|-------------|
| `-e` | the script stops when any command fails |
| `-u` | using an undefined variable is an error |
| `-o pipefail` | a failure of any command in a pipe (<code>&#124;</code>) is passed on |

This trio is the "seat belt" of Bash scripts — it prevents commands from failing silently.

### The `fail()` function

```bash
fail() {
    log "${RED}[ERROR]${NC} $1" "FAILED: $1"
    exit 1
}
```

It is used in every step with the `|| fail "..."` pattern. If a command fails, it is logged, the error shows in the terminal, and the script stops.



### Logging

The script writes its output in two places: to the terminal with coloured messages, and to the `deploy.log` file with timestamped entries. `>> "$LOG_FILE" 2>&1` — both stdout and stderr go to the log file.

To make the script executable:
```bash
chmod +x ~/docker-app/deploy.sh
```

Add it to Git:
```bash
cd ~/docker-app
git add deploy.sh
git commit -m "Add deployment script"
```


```console
k@devserver:~/docker-app$ nano ~/docker-app/deploy.sh
k@devserver:~/docker-app$ chmod +x ~/docker-app/deploy.sh
k@devserver:~/docker-app$ cd ~/docker-app
k@devserver:~/docker-app$ git add deploy.sh
k@devserver:~/docker-app$ git commit -m "Add deployment script"
[master 7b45374] Add deployment script
 1 file changed, 77 insertions(+)
 create mode 100755 deploy.sh
k@devserver:~/docker-app$ ~/docker-app/deploy.sh
==========================================
 Deploy Started — 2026-02-10 19:53:25
==========================================
[1/4] Git pull...
k@devserver:~/docker-app$
```


## Using the script

```bash
./deploy.sh
```

```console
k@devserver:~/docker-app$ chmod +x deploy.sh
k@devserver:~/docker-app$ ./deploy.sh
[2026-02-10 20:09:57] === DEPLOY STARTED ===
[2026-02-10 20:09:57] [1/4] Git pull...
[2026-02-10 20:09:57] [SKIP] There is no git remote
[2026-02-10 20:09:57] [OK] The code is up to date
[2026-02-10 20:09:57] [2/4] Containers stopping...
[2026-02-10 20:09:57] [OK] Stopped
[2026-02-10 20:09:57] [3/4] Pull & Build...
[2026-02-10 20:09:57] [OK] Build finished
[2026-02-10 20:09:57] [4/4] Starting containers...
[2026-02-10 20:09:57] [OK] Started

==========================================
 Container Status
==========================================
NAME                   IMAGE                COMMAND                  SERVICE   CREATED          STATUS                    PORTS
docker-app-adminer-1   adminer:latest       "entrypoint.sh docke…"   adminer   15 seconds ago   Up 7 seconds              0.0.0.0:8081->8080/tcp, [::]:8081->8080/tcp
docker-app-db-1        postgres:16-alpine   "docker-entrypoint.s…"   db        17 seconds ago   Up 10 seconds (healthy)   5432/tcp
docker-app-web-1       nginx:alpine         "/docker-entrypoint.…"   web       15 seconds ago   Up 2 seconds              0.0.0.0:8080->80/tcp, [::]:8080->80/tcp

[2026-02-10 20:09:57] === DEPLOY FINISHED ===
==========================================
 DEPLOY COMPLETE — 2026-02-10 20:09:57
==========================================
k@devserver:~/docker-app$
```

## Checking the logs:
```bash
~/docker-app/deploy.log
```

You can watch:
```bash
tail -f ~/docker-app/deploy.log
```

> 💡 `tail -f` shows the log in real time. Run it in a second terminal during a new deploy and you will see the whole process live.

```console
k@devserver:~/docker-app$ tail -f ~/docker-app/deploy.log
 Container docker-app-db-1 Starting
 Container docker-app-db-1 Started
 Container docker-app-db-1 Waiting
 Container docker-app-adminer-1 Starting
 Container docker-app-adminer-1 Started
 Container docker-app-db-1 Healthy
 Container docker-app-web-1 Starting
 Container docker-app-web-1 Started
[2026-02-10 20:09:57] SUCCESS: containers started
[2026-02-10 20:09:57] DEPLOY SUCCESS
```


## Results

### Deploy automation

During a manual deploy, typing 5-6 commands in sequence every time is not acceptable — it is easy to skip one or run them in the wrong order. The script makes this process standardised and repeatable.

### The error-handling pattern

`command || fail "message"` — an idiomatic Bash pattern. It means: "run the command, and if it fails, call the fail function." Together with `set -e` this gives double protection.

### The first vs the improved version

The first version failed because `git pull` without a remote returns an error and `set -e` stops the script. This is a typical situation — a script cannot always take the "happy path". In the improved version, defensive programming (checking in advance) handles such edge cases correctly.

---

## The updated version: `deploy.sh` on the new VM

On the new VM we use a shorter and safer script, which lives in the `~/docker-app` repo (`deploy.sh`). It differs from the old one: we **do not tear down** the containers; instead `docker compose up -d` recreates only what changed, so the site does not go offline during a redeploy. <br>

### The scheme
```mermaid
flowchart TD
    DEV["💻 A change<br>git push → GitHub"] --> S["./deploy.sh"]
    S --> L{"flock<br>is another deploy running?"}
    L -->|"yes"| X["exit"]
    L -->|"no"| P["git pull --ff-only"]
    P --> U["docker compose up -d --build<br>--remove-orphans"]
    U --> C{"did nginx/ change?"}
    C -->|"yes"| R["docker compose restart web"]
    C -->|"no"| H
    R --> H["health check<br>curl 127.0.0.1:8080 → 200"]
    H -->|"200"| OK["✅ log + docker compose ps"]
    H -->|"10 attempts failed"| ERR["❌ log + docker compose logs"]
```

### What each part does and why
| Part | Why |
|--------|-------|
| `set -euo pipefail` | the script stops at the first error: after a bad `pull`, `docker compose up` does not run |
| `flock -n` | two deploys at the same time (manual + cron) do not corrupt each other's state |
| <code>[ -f .env ] &#124;&#124; exit</code> | `.env` is not in Git (`.gitignore`); without it the DB password would be empty |
| `git pull --ff-only` | only a fast-forward update; if a change was made by hand on the server and there is a conflict, the deploy stops instead of creating a strange merge |
| comparing the `OLD`/`NEW` commits | the log shows what it was and what it became; it is also used to find out which files changed |
| `docker compose up -d --build --remove-orphans` | recreates the changed service and leaves the rest alone. `--build` is for a future Dockerfile, `--remove-orphans` cleans up removed services |
| `restart web` when `nginx/` changed | `index.html` and `nginx.conf` are bound into the container as files (bind mount); compose does not notice changes to their contents, so `up -d` alone is not enough |
| health check (10 attempts × 2 s) | `up -d` finishes successfully even when the app is failing. `curl` checks that it really answers |
| the log `~/deploy-docker-app.log` | the deploy history is available even when something goes wrong |

### Requirement: a GitHub remote
`git pull` needs a remote. We gave the VM a **deploy key** (an SSH key for this one repo only):

```bash
ssh-keygen -t ed25519 -f ~/.ssh/github_docker_app -N "" -C "myubuntuserver-deploy"
```
We added the public part on GitHub: repo → Settings → Deploy keys (✔ Allow write access). An alias in `~/.ssh/config`: <br>
```text
Host github-docker-app
    HostName github.com
    User git
    IdentityFile ~/.ssh/github_docker_app
    IdentitiesOnly yes
```

| Decision | Why |
|----------------|-------|
| a deploy key, not a personal token | if it leaks, only this one repo is affected, not the whole GitHub account |
| the repo is private | the configuration structure and the services in compose should not be public |
| checking the fingerprint on the first `ssh` | `SHA256:+DiY3wvv...CqU` matches GitHub's official one, i.e. we are talking to the real GitHub |

### Real results
(The script's log messages are in Georgian; they are shown translated here.)

**Test 1: no change**
```text
$ ./deploy.sh
[2026-11-15 23:35:21] git pull origin/main (now: 1e4d26a)
Already up to date.
[2026-11-15 23:35:23] no new commit
[2026-11-15 23:35:23] rebuilding/updating the containers
 ✔ Container docker-app-web-1      Running
[2026-11-15 23:35:25] OK: http://127.0.0.1:8080/ -> 200 (1e4d26a)
```
The containers were not restarted (`Running`); the script can safely be run again and again. <br>

**Test 2: a change from GitHub**
From a second copy (`~/docker-app-edit`) we added a line to `index.html` and ran `git push`. Then: <br>
```text
$ ~/docker-app/deploy.sh
[2026-11-15 23:36:11] git pull origin/main (now: ce2e325)
Updating ce2e325..e6fdfa1
Fast-forward
 nginx/index.html | 1 +
[2026-11-15 23:36:13] updated: ce2e325 -> e6fdfa1
[2026-11-15 23:36:13] rebuilding/updating the containers
[2026-11-15 23:36:14] nginx/ changed -> web restart
 ✔ Container docker-app-web-1  Started
[2026-11-15 23:36:15] OK: http://127.0.0.1:8080/ -> 200 (e6fdfa1)

$ curl -s http://127.0.0.1:8080/ | grep "deploy test"
<p>deploy test</p>
```
The `web` container was restarted with the new contents, and `curl` returns the new line. A full deploy with one command, in ~4 seconds. <br>

!!! tip "Why `docker compose up -d` was not enough"
    `up -d` recreates a container only when the compose file or the image changes. A change to a bind-mounted file does not trigger that, so on the first attempt the page stayed old. The script checks with `git diff` whether `nginx/` changed, and only then runs `restart web`.

### Further improvements
- **Rollback:** on failure, `git reset --hard $OLD` and a new `up -d`, so that the site returns to the last working version.
- **Automatic runs:** polling like in Task 9 (cron/systemd timer) or a GitHub webhook; the VM cannot be reached from the internet, so polling is more realistic.
