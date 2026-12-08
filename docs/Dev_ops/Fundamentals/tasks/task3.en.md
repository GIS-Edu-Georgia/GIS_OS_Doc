# Task 3 — Static IP Configuration

## Check Network Interfaces

First, we check the names of the interfaces:

```bash
ip a
```
We find the Host-Only interface (e.g. enp0s3 or enp0s8).

!!! info 
    If you see 10.0.2.15, that is the internet (NAT) adapter. <br>
    If you see 192.168.56.101, that is the Host-Only adapter. <br>
    
We open the Netplan configuration file:

```bash
sudo nano /etc/netplan/00-installer-config.yaml
```

## Network Configuration
- The configuration file:
```yaml
network:
  version: 2
  ethernets:
    enp0s3:
      dhcp4: no
      addresses:
        - 192.168.56.101/24
    enp0s8:
      dhcp4: true
      nameservers:
        addresses: [1.1.1.1, 8.8.8.8]
```
!!! tip
    ++ctrl+x++ closes the open file <br>
    ++y++ confirms saving the changes <br>
    ++enter++ accepts the file name, and the file is closed <br>
    
## Secure File Permissions

We give the Netplan file secure permissions:
```bash
sudo chmod 600 /etc/netplan/00-installer-config.yaml
```

## Apply Configuration

Applying the changes:
```bash
sudo netplan apply
```

## Test

View the addresses: `ip a` (see whether enp0s8 got an IP address, for example 10.0.2.15). <br>

Check the outside connection (by IP): `ping -c 4 8.8.8.8` (if the pings go through, the internet is there, even if names may not resolve yet). <br>

Check DNS (by name): `ping -c 4 google.com` <br>
