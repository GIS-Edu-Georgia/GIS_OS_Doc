# Ubuntu Server Installation Guide

This document describes the resources used when installing Ubuntu Server
and the configuration of the virtual machine.

---

## 💻 Virtual machine resource configuration

When installing Ubuntu Server, the virtual machine was given the following resources:

- 💾 RAM: **8 GB**
- ⚙️ CPU: **4 Core**
- 💽 Disk: **50 GB**

This configuration ensures stable operation for DevOps practice.

---

## 📊 RAM Allocation Table

When allocating RAM in VirtualBox, the values are entered **in MB**.

Here is a conversion table:

| Gigabytes (GB) | Megabytes (MB) |
|---------------|---------------|
| 4 GB | 4096 MB |
| 6 GB | 6144 MB |
| 8 GB | 8192 MB |
| 10 GB | 10240 MB |
| 12 GB | 12288 MB |
| 16 GB | 16384 MB |

---

## 📌 Note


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
| Disk encryption | LUKS + recovery key (with a password) |
| SSH | ticked to be enabled |
| OpenSSH Server | installed |
| User | a user was created with a password |

---

## 🔐 Security

- The disk is protected with **LUKS encryption**  
- A **recovery key** is used for recovery  
- **OpenSSH Server** is installed for remote access  
- SSH was enabled during installation  

---

## 📦 Installing OpenSSH Server

The commands for installing it by hand, for reference:

```bash
sudo apt update
sudo apt install openssh-server -y
sudo systemctl enable ssh
sudo systemctl start ssh
```
