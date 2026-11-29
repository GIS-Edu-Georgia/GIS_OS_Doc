# 🚀 Task 14 — Docker Installation

---

## 📦 Required packages
First, let's update the package list and install
the required dependencies:

```bash
sudo apt update
```
```bash
sudo apt install ca-certificates curl gnupg -y
```


| Package | Purpose |
|--------|-------------|
| `ca-certificates` | the trust chain of SSL certificates — needed for HTTPS connections |
| `curl` | downloading data from URLs |
| `gnupg` | managing GPG keys — for authenticating the repository |


## 🔐 Adding Docker's official repository

### Importing the GPG key

To verify that Docker's packages are genuine, we need their GPG key:

```bash
sudo install -m 0755 -d /etc/apt/keyrings

curl -fsSL https://download.docker.com/linux/ubuntu/gpg | \
sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
```

```bash
sudo chmod a+r /etc/apt/keyrings/docker.gpg
```
> 💡 The `--dearmor` flag converts the text GPG key into the binary format that `apt` needs.

### Adding the repository

```bash
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \
https://download.docker.com/linux/ubuntu \
$(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

This command automatically detects the system's architecture (`amd64`) and the Ubuntu version (`noble`), and then adds the matching repository.


🐳 Installing Docker

Let's update the package list (including the new repository) and install Docker:


```bash
sudo apt update
```

```bash
sudo apt install docker-ce docker-ce-cli containerd.io \
docker-buildx-plugin docker-compose-plugin -y
```


What gets installed:

| Package | Purpose |
|--------|-------------|
| `docker-ce` | Docker Engine — the main service (daemon) |
| `docker-ce-cli` | Docker CLI — the command-line interface |
| `containerd.io` | the container runtime — Docker's "engine" |
| `docker-buildx-plugin` | extended build capabilities (multi-platform) |
| `docker-compose-plugin` | Docker Compose v2 — managing multi-container applications |

## 📋 The installation process (output)

```console
k@devserver:~$ sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin -y
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following additional packages will be installed:
  docker-ce-rootless-extras libslirp0 pigz slirp4netns
Suggested packages:
  cgroupfs-mount | cgroup-lite docker-model-plugin
The following NEW packages will be installed:
  containerd.io docker-buildx-plugin docker-ce docker-ce-cli docker-ce-rootless-extras docker-compose-plugin libslirp0 pigz slirp4netns
0 upgraded, 9 newly installed, 0 to remove and 2 not upgraded.
Need to get 96.7 MB of archives.
After this operation, 391 MB of additional disk space will be used.
Get:1 http://ge.archive.ubuntu.com/ubuntu noble/universe amd64 pigz amd64 2.8-1 [65.6 kB]
Get:2 https://download.docker.com/linux/ubuntu noble/stable amd64 containerd.io amd64 2.2.1-1~ubuntu.24.04~noble [23.4 MB]
Get:3 http://ge.archive.ubuntu.com/ubuntu noble/main amd64 libslirp0 amd64 4.7.0-1ubuntu3 [63.8 kB]
Get:4 http://ge.archive.ubuntu.com/ubuntu noble/universe amd64 slirp4netns amd64 1.2.1-1build2 [34.9 kB]
Get:5 https://download.docker.com/linux/ubuntu noble/stable amd64 docker-ce-cli amd64 5:29.2.1-1~ubuntu.24.04~noble [16.3 MB]
Get:6 https://download.docker.com/linux/ubuntu noble/stable amd64 docker-ce amd64 5:29.2.1-1~ubuntu.24.04~noble [22.5 MB]
Get:7 https://download.docker.com/linux/ubuntu noble/stable amd64 docker-buildx-plugin amd64 0.31.1-1~ubuntu.24.04~noble [20.3 MB]
Get:8 https://download.docker.com/linux/ubuntu noble/stable amd64 docker-ce-rootless-extras amd64 5:29.2.1-1~ubuntu.24.04~noble [6,387 kB]
Get:9 https://download.docker.com/linux/ubuntu noble/stable amd64 docker-compose-plugin amd64 5.0.2-1~ubuntu.24.04~noble [7,721 kB]
Fetched 96.7 MB in 14s (7,017 kB/s)
Selecting previously unselected package containerd.io.
(Reading database ... 89575 files and directories currently installed.)
Preparing to unpack ...
...
No VM guests are running outdated hypervisor (qemu) binaries on this host.
```

## 👤 Adding the user to the docker group


By default Docker requires `sudo`. For an ordinary user to run Docker commands without `sudo`, the user has to be added to the `docker` group:

To work without sudo:
```bash
sudo usermod -aG docker $USER
```
> ⚠️ **Important:** for the change to take effect you need to start a new session. There are two ways:


**Option A** — in the current terminal:
```bash
newgrp docker
```

**Option B** — refreshing the whole session (more reliable):
```bash
# log out and log in again
exit
# a new SSH connection
```

## Checking the installation


### ✅ Checking (without sudo)


```bash
docker --version
```
```
Docker version 29.2.1, build a5c7197
```

```bash
docker compose version
```
```
Docker Compose version v5.0.2
```

```console
k@devserver:~$ docker --version
Docker version 29.2.1, build a5c7197

k@devserver:~$ docker compose version
Docker Compose version v5.0.2
```

## 🧪 Test — hello-world

To check that Docker is fully working, let's run a test container:

```bash
docker run hello-world
```


```console
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
17eec7bbc9d7: Pull complete
ea52d2000f90: Download complete
Digest: sha256:05813aedc15fb7b4d732e1be879d3252c1c9c25d885824f6295cab4538cb85cd
Status: Downloaded newer image for hello-world:latest

Hello from Docker!
This message shows that your installation appears to be working correctly.

```

> ✅ If this message appears, Docker is installed correctly and works without `sudo`.


## ⚡ Alternative: Docker from Ubuntu's repository (the quick option)
The way described above uses Docker's official repository (`docker-ce`). A simpler option is Ubuntu's own packages, which install with one command and do not need the GPG key to be imported by hand: <br>
```bash
sudo apt update
```
```bash
sudo apt install -y docker.io docker-compose-v2
```
```bash
sudo systemctl enable --now docker
```
```bash
sudo usermod -aG docker $USER
```
The change takes effect in a new session (`exit` and log in again, or `newgrp docker`). Checking: <br>
```bash
groups
```
```console
k adm cdrom sudo dip plugdev users lxd docker
```
The `docker` group appears in the list. <br>

### The result (without sudo)
```bash
docker --version
```
```console
Docker version 29.1.3, build 29.1.3-0ubuntu4.1
```
```bash
docker compose version
```
```console
Docker Compose version 2.40.3+ds1-0ubuntu1
```
```bash
docker run --rm hello-world
```
```console
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
4f55086f7dd0: Pull complete
d5e71e642bf5: Download complete
Digest: sha256:c567b231f65614688711a75f31518a064258a51d442117a3e771a3a8fdba78ef
Status: Downloaded newer image for hello-world:latest

Hello from Docker!
This message shows that your installation appears to be working correctly.
```
`--rm` deletes the container automatically after it has run. <br>

### What is the difference between `docker-ce` and `docker.io`
| | `docker-ce` (official repo) | `docker.io` (Ubuntu's repo) |
|---|---|---|
| Who builds the package | Docker | Ubuntu |
| Version name | e.g. `29.2.1` | e.g. `29.1.3-0ubuntu4.1` |
| Installation | more steps (key, repo) | one `apt install` |
| Updates | new versions arrive sooner | the version follows Ubuntu's releases |

Both give the same result and meet Task 14's requirements (`docker --version`, `docker compose version` without sudo). Do not install both at the same time. <br>

### The difference between `docker compose` and `docker-compose`
!!! warning "A plugin versus a separate program"
    The names sound the same, but they are two different things:

    - **`docker compose`** (with a space) — the new **plugin**, part of Docker. Version 2.x (e.g. `2.40.3`). Today it is the correct, current command.
    - **`docker-compose`** (with a hyphen) — the old **separate program** (v1, written in Python). It needs a separate installation and is no longer maintained.

    The task text says `docker-compose --version`, but on a system set up with these instructions `docker compose version` is what works. If you need the hyphenated variant: `sudo apt install -y docker-compose`. The file format (`docker-compose.yml`) is the same for both.

## 📖 Additional information

## How hello-world works behind the scenes

```mermaid
flowchart TD
    A["🖥️ <b>Docker CLI</b><br/>docker run hello-world"] 
    B["⚙️ <b>Docker Daemon</b><br/>receives the command"]
    C{"🔍 Is the image<br/>available locally?"}
    D["🌐 <b>Docker Hub</b><br/>downloading the image"]
    E["📦 <b>The image is ready</b><br/>hello-world:latest"]
    F["🚀 <b>Creating the container</b><br/>from the image"]
    G["📝 <b>Output</b><br/>Hello from Docker!"]
    H["🛑 <b>The container finishes</b><br/>exit code: 0"]

    A -->|"1. sending the command"| B
    B -->|"2. looking for the image"| C
    C -->|"❌ no"| D
    C -->|"✅ yes"| E
    D -->|"3. Pull complete"| E
    E -->|"4. starting the container"| F
    F -->|"5. printing the message"| G
    G -->|"6. the process ends"| H

    style A fill:#2496ED,stroke:#1a6fb5,color:#fff
    style B fill:#2496ED,stroke:#1a6fb5,color:#fff
    style C fill:#f59e0b,stroke:#d97706,color:#fff
    style D fill:#8b5cf6,stroke:#7c3aed,color:#fff
    style E fill:#10b981,stroke:#059669,color:#fff
    style F fill:#2496ED,stroke:#1a6fb5,color:#fff
    style G fill:#10b981,stroke:#059669,color:#fff
    style H fill:#6b7280,stroke:#4b5563,color:#fff

```

1. The **Docker CLI** sends the command to the Docker Daemon
2. The **daemon** looks for the `hello-world` image locally — and does not find it
3. The **daemon** downloads the image from Docker Hub
4. The **daemon** creates a container from that image and starts it
5. The container prints the message and finishes

---

## 📎 Useful links

- [Docker Hub](https://hub.docker.com/) — the registry of container images
- [Docker Documentation](https://docs.docker.com/get-started/) — the official documentation
- [Docker Compose Docs](https://docs.docker.com/compose/) — the Compose guide
