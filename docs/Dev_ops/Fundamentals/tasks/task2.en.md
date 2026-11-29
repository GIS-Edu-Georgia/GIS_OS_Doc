# Task 2 — Network Setup

## Network Configuration Overview

- Two adapters are enabled in the VM:
  1. Adapter 1: NAT
  2. Adapter 2: Host-Only

- Ubuntu interfaces:
  - `lo` — loopback
  - `enp0s3` — NAT
  - `enp0s8` — Host-Only

## VirtualBox Network Configuration

Open VirtualBox and follow these steps:

1. Click: **Machine → Settings → Network**

2. Configure the adapters:

  Adapter 1
   - ✅ Enable Network Adapter  
   - 🌐 Attached to: **Host-Only Adapter**

  Adapter 2
   - ✅ Enable Network Adapter  
   - 🌐 Attached to: **NAT**

---

!!! note "**Note:**"
    The Host-Only Adapter is used for local communication, and NAT for internet access.



## **Useful Bash Commands**

```bash
# check the IPs and interfaces
ip a
ip link
```

!!! warning
    You may need to change the network configuration file. <br>
    Access to the file must be kept secure! <br>
    And do not forget the warnings from Netplan. <br>

```bash
sudo chmod 600 /etc/netplan/00-installer-config.yaml
```
```bash
WARNING: Permissions for /etc/netplan/00-installer-config.yaml are too open
```
