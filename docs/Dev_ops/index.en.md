# Dev Ops

The Dev Ops section teaches you how to run, secure and maintain servers and services: Linux administration, networking and security, web servers, containers, automation, monitoring and backup.

The section has two **separate** tracks. They are based on different operating systems and container tools, so do not carry the commands of one track over to the other.

## Two tracks

=== "Track A: DevOps fundamentals"

    **Ubuntu Server + Docker.** A general path from scratch: a virtual machine, Linux, networking and SSH, Bash and cron, Git, Nginx, Docker, CI/CD, monitoring, backup and production architecture. Source: the MyDevOps lab, 27 practical tasks.

    - [Track A: main page](Fundamentals/index.md)
    - [Resources and certifications](Fundamentals/resources.md)

=== "Track B: GIS infrastructure"

    **Fedora Server + Podman.** Infrastructure intended for GIS services: GeoServer, PostGIS, MapStore, a web server and cloud computing. This is OSDoc's existing Dev Ops material, which is unchanged.

    - [Module plan (Fedora Server, Podman, PostGIS, GeoServer)](Other/Steps.md)

## Comparing the tracks

| | **Track A: DevOps fundamentals** | **Track B: GIS infrastructure** |
|---|---|---|
| Operating system | Ubuntu Server | Fedora Server |
| Containers | Docker, Docker Compose | Podman (rootless), Podman-Compose |
| Package manager | `apt` | `dnf` |
| Firewall | `ufw` | `firewalld` |
| Security | SSH key, `fail2ban`, `ufw` | SELinux, `firewalld`, `fail2ban` |
| Focus | general Linux and DevOps skills | deploying and managing GIS services |
| Who it is for | beginners, from scratch | those who already have basic Linux knowledge |

For a detailed comparison, see [Learning tracks](Tracks.md).

!!! warning "Commands depend on the operating system"
    Each track's commands are tied to its own operating system and container tool. For example, packages are installed with `apt` on Ubuntu and with `dnf` on Fedora; the firewall is managed by `ufw` on Ubuntu and by `firewalld` on Fedora; containers are Docker in Track A and Podman in Track B. So work through one track to the end on the same system, and do not copy the other track's commands over directly.

## Track A: materials

Every page belongs to [Track A](Fundamentals/index.md).

| Topic | Where |
|---|---|
| Environment | [Installing VirtualBox](Fundamentals/setup/setup-virtualbox.md), [Installing Ubuntu](Fundamentals/setup/setup-ubuntu.md), [Virtual Machine (Task 1)](Fundamentals/tasks/task1.md) |
| Linux | [Linux Academy](Fundamentals/academy/linux/index.md), [Filesystem hierarchy](Fundamentals/linux/filesystem-hierarchy.md), [Linux Cheat Sheet](Fundamentals/linux/cheatsheet.md), [User and Permission Management](Fundamentals/tasks/task6.md), [Practice: the first week](Fundamentals/linux-week1/index.md), [Practice: administration](Fundamentals/linux-practice2/index.md), [Practice: networking](Fundamentals/linux-network/index.md) |
| Networking and security | [Network Setup](Fundamentals/tasks/task2.md), [SSH Configuration](Fundamentals/tasks/task4.md), [Firewall Setup](Fundamentals/tasks/task7.md), [Network Diagnostics](Fundamentals/tasks/task22.md), [Security Audit](Fundamentals/tasks/task23.md) |
| Web server | [Web Server Installation](Fundamentals/tasks/task8.md), [Reverse Proxy Configuration](Fundamentals/tasks/task16.md), [SSL Certificate](Fundamentals/tasks/task17.md) |
| Docker | [Docker Installation](Fundamentals/tasks/task14.md), [Containerized Application](Fundamentals/tasks/task15.md), [Docker infrastructure](Fundamentals/production/docker-infrastructure.md) |
| Production | [Production architecture](Fundamentals/production/index.md), [Nginx](Fundamentals/production/nginx.md), [CI/CD](Fundamentals/production/cicd.md), [Monitoring](Fundamentals/production/monitoring.md), [Backup and recovery](Fundamentals/production/backup-recovery.md) |
| Reference | [Command reference](Fundamentals/commands.md), [Troubleshooting reference](Fundamentals/troubleshooting.md) |
| Self-check | [DevOps quizzes](Fundamentals/quiz.md) |

## Track B: materials

| Topic | Where |
|---|---|
| Plan | [Module plan (Fedora Server, Podman, PostGIS, GeoServer)](Other/Steps.md) |
| GeoServer | [Java Heap and Dump](GeoServer/Theory/Java_Heap_and_Dump_GeoServer.md) |
| Web server | [HTTP methods in the GIS stack](Web_server/http.md) |
| Cloud | [Cloud computing in GIS](Cloud/cloud-computing-gis.md) |

!!! note "Track B is growing"
    Track B still has fewer pages than Track A. New material will be added according to the module plan.

## Recommended order

```mermaid
flowchart LR
    L["Linux basics<br>(Linux section)"] --> A["Track A<br>Ubuntu + Docker"]
    A --> Q["Quizzes<br>(Quiz Hub)"]
    A --> B["Track B<br>Fedora + Podman"]
    Q --> B
```

1. **Linux basics.** If Linux is new to you, first go through the [Linux section](../Linux/intro.md).
2. **Track A, in order.** Start from the [main page](Fundamentals/index.md): environment, Linux, networking, web server, Docker, automation, and finally production architecture.
3. **Test yourself with quizzes.** After each topic, check your knowledge in the [DevOps quizzes](Fundamentals/quiz.md) or on the [Quiz Hub](../Quiz/index.md), where the GIS and DevOps quizzes are together.
4. **Track B.** Only then move on to GIS infrastructure (Fedora, Podman, GeoServer): the Linux, networking and security ideas learned in Track A apply there too, but the commands and tools are different.

Before starting either track, see the [comparison of the learning tracks](Tracks.md).
