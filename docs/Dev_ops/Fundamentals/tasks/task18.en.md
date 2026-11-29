# Task 18 — Git Repository Setup



## Architecture

```mermaid
flowchart TD
    subgraph WORKING["📁 Working Directory — ~/docker-app"]
        F1[".gitignore"]
        F2["docker-compose.yml"]
        F3["nginx/index.html"]
        F4["nginx/nginx.conf"]
        F5[".env ❌"]
        F6["pgdata/ ❌"]
    end

    subgraph STAGING["📋 Staging Area — git add"]
        S1[".gitignore"]
        S2["docker-compose.yml"]
        S3["nginx/index.html"]
        S4["nginx/nginx.conf"]
    end

    subgraph REPO["🗄️ Local Repository — git commit"]
        C1["b7555e1\nInitial commit"]
    end

    F1 & F2 & F3 & F4 -->|"git add ."| STAGING
    F5 & F6 -.->|"excluded by .gitignore"| WORKING
    STAGING -->|"git commit -m '...'"| REPO
```


## Git's global configuration

These settings are set once and are used in every repository:

```bash
git config --global user.name "your-name"
git config --global user.email "12345678+your-username@users.noreply.github.com"
git config --global init.defaultBranch main
```

| Parameter | Purpose |
|-----------|-------------|
| `user.name` | the author's name in commits |
| `user.email` | the author's email in commits |
| `init.defaultBranch main` | a new repo's default branch will be `main` (not `master`) |

> 💡 The `init.defaultBranch` setting was added in Git 2.28. In modern practice the name `main` is the standard (GitHub and GitLab both use it).

```console
k@devserver:~/docker-app$ git config --global user.name "your-name"
k@devserver:~/docker-app$ git config --global user.email "12345678+your-username@users.noreply.github.com"
k@devserver:~/docker-app$ cd ~/docker-app
k@devserver:~/docker-app$ git init
hint: Using 'master' as the name for the initial branch. This default branch name
hint: is subject to change. To configure the initial branch name to use in all
hint: of your new repositories, which will suppress this warning, call:
hint:
hint:   git config --global init.defaultBranch <name>
hint:
hint: Names commonly chosen instead of 'master' are 'main', 'trunk' and
hint: 'development'. The just-created branch can be renamed via this command:
hint:
hint:   git branch -m <name>
Initialized empty Git repository in /home/k/docker-app/.git/


git config --global init.defaultBranch main
```


## Initialising the repository

```bash
cd ~/docker-app
git init
```

```
Initialized empty Git repository in /home/k/docker-app/.git/
```

`git init` creates a `.git/` directory in the project folder — this is where Git's whole history, the branches and the configuration are stored. This directory must not be deleted or changed by hand.



## Creating .gitignore

Not every file should go into version control. `.gitignore` defines which files/directories are excluded:

```bash
nano .gitignore
```

```console
.env
*.log
pgdata/
```

| Pattern | What it excludes | Why |
|---------|-----------------|-------|
| `.env` | the environment variables file | it may contain passwords and API keys |
| `*.log` | any `.log` file | logs are temporary data and do not belong in the repo |
| `pgdata/` | PostgreSQL's data directory | binary data, large in size, and managed by a Docker volume |

> 💡 The `.gitignore` file itself must be committed — it is part of the project and applies the same way to every team member.


## Adding the files and the initial commit

### Staging (git add)

```bash
git add .
git status
```

```
On branch master

No commits yet

Changes to be committed:
        new file:   .gitignore
        new file:   docker-compose.yml
        new file:   nginx/index.html
        new file:   nginx/nginx.conf
```

`git add .` adds every file (except those excluded by `.gitignore`) to the staging area. `git status` shows what is waiting to be committed.

### Commit

```bash
git commit -m "Initial commit: Nginx + PostgreSQL + Adminer docker-compose app"
```

```
[master (root-commit) b7555e1] Initial commit: Nginx + PostgreSQL + Adminer docker-compose app
 4 files changed, 147 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 docker-compose.yml
 create mode 100644 nginx/index.html
 create mode 100644 nginx/nginx.conf
```

---

## 5. Checking

### The commit history

```bash
git log
```

```
commit b7555e19618a377c98b79c7203013bb54095725a (HEAD -> master)
Author: your-name <12345678+your-username@users.noreply.github.com>
Date:   Tue Feb 10 19:46:32 2026 +0000

    Initial commit: Nginx + PostgreSQL + Adminer docker-compose app
```

### The files in the repo

```bash
git ls-files
```

```
.gitignore
docker-compose.yml
nginx/index.html
nginx/nginx.conf
```

> ✅ 4 files — `.env`, `*.log` and `pgdata/` were correctly excluded by `.gitignore`.








Adding the files and the initial commit:
```bash
git add .
git status
git commit -m "Initial commit: Nginx + PostgreSQL + Adminer docker-compose app"
```
```console
k@devserver:~/docker-app$ git add .
k@devserver:~/docker-app$ git status
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .gitignore
        new file:   docker-compose.yml
        new file:   nginx/index.html
        new file:   nginx/nginx.conf

k@devserver:~/docker-app$ git commit -m "Initial commit: Nginx + PostgreSQL + Adminer docker-compose app"
[master (root-commit) b7555e1] Initial commit: Nginx + PostgreSQL + Adminer docker-compose app
 4 files changed, 147 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 docker-compose.yml
 create mode 100644 nginx/index.html
 create mode 100644 nginx/nginx.conf
```

Checking:
```bash
git log
```
```console
k@devserver:~/docker-app$ git log
commit b7555e19618a377c98b79c7203013bb54095725a (HEAD -> master)
Author: your-name <12345678+your-username@users.noreply.github.com>
Date:   Tue Feb 10 19:46:32 2026 +0000

    Initial commit: Nginx + PostgreSQL + Adminer docker-compose app

```
You will see:
```console
commit abc123... (HEAD -> master)
Author: Kapo <your@email.com>
Date:   Tue Feb 10 ...

    Initial commit: Nginx + PostgreSQL + Adminer docker-compose app
```

6. Which files are in the repo:
```bash
git ls-files
```

```console

.gitignore
docker-compose.yml
nginx/index.html
nginx/nginx.conf

k@devserver:~/docker-app$ git ls-files
.gitignore
docker-compose.yml
nginx/index.html
nginx/nginx.conf
```


## Results

### Git's three areas

In Git, files move between three areas:

**Working Directory** → `git add` → **Staging Area** → `git commit` → **Repository**

The working directory is what you see in the file system. `git add` prepares changes for the commit (staging). `git commit` finally saves a snapshot into the history.

### Why .gitignore matters

Sensitive data (passwords, API keys), binary files (database data) and temporary files (logs) must not get into Git's history. A password that has once been committed is very hard to remove from the history — so `.gitignore` must be created right at the start of the project.

### Commit messages

A good commit message describes briefly and precisely what changed. For the initial commit, describing what the project consists of is the right approach. Later commits should describe more specific changes, for example: `"Add health check endpoint"`, `"Fix adminer proxy path"`.

---

## The updated version: Git on the new VM (`myubuntuserver`)

```mermaid
flowchart TD
    A["git config --global<br>name, noreply email, defaultBranch main"] --> B["git init<br>~/docker-app"]
    B --> C[".gitignore<br>.env, *.log, *.swp"]
    C --> D[".env.example<br>DB_PASSWORD=CHANGE_ME"]
    D --> E["git add .<br>git status: .env does not appear"]
    E --> F["git commit<br>1e4d26a"]
    F --> G["git branch -m main<br>git check-ignore -v .env"]
```

### What we did and why
| Step | Why |
|--------|-------|
| `git config --global user.email` = the GitHub noreply address | a commit's email stays in the history forever and is visible to everyone once published on GitHub. The noreply address hides the real email |
| `.gitignore` **before `git add`** | `.env` contains `DB_PASSWORD`. A password that got into Git can be recovered from the history later, even after the file is deleted |
| `.env.example` (`sed 's/=.*/=CHANGE_ME/' .env`) | shows which variables are needed, without the real values. A newcomer copies it to `.env` and fills it in |
| `git status` before the commit | we check the staged list: `.env` does not appear |
| `git check-ignore -v .env` | checks that `.env` is **really ignored** by the rule `.gitignore:1:.env`, and was not just left out by chance |
| `git ls-files` | the list of files Git tracks: five files, without `.env` |

### Real results
```text
$ git add . && git status
On branch master
No commits yet
Changes to be committed:
        new file:   .env.example
        new file:   .gitignore
        new file:   docker-compose.yml
        new file:   nginx/index.html
        new file:   nginx/nginx.conf

$ git commit -m "Initial commit: docker-compose app with nginx proxy"
[master (root-commit) 1e4d26a] Initial commit: docker-compose app with nginx proxy
 5 files changed, 75 insertions(+)

$ git branch -m main
$ git check-ignore -v .env
.gitignore:1:.env       .env
$ git ls-files
.env.example
.gitignore
docker-compose.yml
nginx/index.html
nginx/nginx.conf
$ git status -sb | head -n 1
## main
```

### Problems we ran into
| Symptom | Cause | Fix |
|----------|--------|-------------|
| `Author identity unknown` / `unable to auto-detect email address` | Git needs a name and email for a commit, and on the new VM the config was not set yet | `git config --global user.name ...` and `user.email ...`, then commit again |
| the branch came out as `master` instead of `main` | `git init` ran before `init.defaultBranch main` was set (the config applies only to new repos) | `git branch -m main`. Better to run `git config` before `git init` |

!!! tip "The lesson"
    The order of the configuration matters: first `git config`, then `git init`, then `.gitignore`, then `git add`. Fixing a flaw after the first commit (a password, the wrong author) costs far more.
