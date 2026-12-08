# Ubuntu Server Installation Guide

This document describes the resources used when installing the Ubuntu recovery server
and the configuration of the virtual machine.

---

## 💻 Virtual machine resource configuration

When installing Ubuntu Server, the virtual machine was given the following resources:

- 💾 RAM: **10 GB**
- ⚙️ CPU: **4 Core**
- 💽 Disk: **50 GB**

This configuration ensures stable operation for DevOps practice.

---

# Standard Ubuntu Server configuration

Below are the main settings used when installing Ubuntu Server and during its initial configuration.

---

## 🔧 Main settings

| Setting | Value (default) |
|----------|------------------------|
| Language | English (US) |
| Keyboard | English (US) |
| Network | DHCP (automatic IP address) |
| Mirror address | http://ge.archive.ubuntu.com/ubuntu/ |
| Disk setup | LVM – use the entire disk |
| Disk encryption | not enabled |
| SSH | ticked to be enabled |
| OpenSSH Server | installed |
| User | a user was created with a password |

---

!!! info "Security"
    - **OpenSSH Server** is installed for remote access  
    - SSH was enabled during installation  

---
