# Dev Ops: learning tracks

The Dev Ops section has two **separate** tracks. They are based on different systems, so their commands must not be mixed up.

| | **Track A: DevOps fundamentals** | **Track B: GIS infrastructure** |
|---|---|---|
| System | Ubuntu Server | Fedora Server |
| Containers | Docker, Docker Compose | Podman (rootless), Podman-Compose |
| Packages | `apt` | `dnf` |
| Firewall | `ufw` | `firewalld` |
| Security | SSH key, `fail2ban`, `ufw` | SELinux, `firewalld`, `fail2ban` |
| Focus | a general Linux and DevOps path: virtual machine, Nginx, Docker, Git, backup | GIS services: GeoServer, PostGIS, MapStore |
| Source | the MyDevOps lab | OSDoc's existing material |

## Track A: DevOps fundamentals (Ubuntu / Docker)

A general path from scratch: Linux, networking, Bash, Git, Nginx, Docker, CI/CD, monitoring, backup and production architecture. It contains 27 practical tasks, lessons, a command reference and quizzes.

- [Track A: main page](Fundamentals/index.md)
- [Quizzes (DevOps)](Fundamentals/quiz.md)

## Track B: GIS infrastructure (Fedora / Podman)

The existing Dev Ops material for GIS servers. Its content is unchanged:

- [Module plan (Fedora Server, Podman, PostGIS, GeoServer)](Other/Steps.md)
- [GeoServer: Java Heap and Dump](GeoServer/Theory/Java_Heap_and_Dump_GeoServer.md)
- [HTTP methods in the GIS stack](Web_server/http.md)
- [curl](Other/curl.md)
- [Cloud computing in GIS](Cloud/cloud-computing-gis.md)

## Related material

- [Linux for geographers](../Linux/intro.md)
- [Quiz main page](../Quiz/index.md)

!!! warning "Mixing the tracks"
    Track A's instructions (`apt`, `ufw`, Docker) are **not** adapted for Fedora, and Track B's (`dnf`, `firewalld`, SELinux, Podman) are not adapted for Ubuntu. Choose one track and follow its commands to the end.
