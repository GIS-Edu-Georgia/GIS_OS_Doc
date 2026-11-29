# 🖥️ Virtual Machine Setup – Ubuntu Server

To install Ubuntu Server, use **VirtualBox** on any operating system.  
Configure the following settings for the VM:

- **RAM:** 8 GB  
- **CPU:** 4 Cores  
- **Disk:** 50 GB

---

## 🌐 Network Configuration

The network configuration applied to the VM:

| Adapter | Type | Use |
|---------|------|------------|
| Adapter 1 | NAT | internet access inside the VM |
| Adapter 2 | Host-Only | SSH connection from the host machine |


> ✅ Result: the VM has internet access, SSH can be used from the host, and when needed the VM can communicate on the network.

---

## 🔧 Additional notes

- The Host-Only network is essential for **remote administration**.    
- NAT provides fast and simple internet access inside the VM.  

---
