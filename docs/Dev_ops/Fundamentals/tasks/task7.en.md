# Task 7 — Firewall Setup

## Opening ports

This is what the ports and their types look like by default. <br>
Before you activate the firewall, open one by one the "doors" you need: <br>

- SSH (port 22): 
```bash
sudo ufw allow ssh (or sudo ufw allow 22/tcp)
```

- HTTP (port 80): 
```bash
sudo ufw allow http (or sudo ufw allow 80/tcp)
```

- HTTPS (port 443): 
```bash
sudo ufw allow https (or sudo ufw allow 443/tcp)
```

Run these commands in the console
```bash
sudo ufw allow ssh
```
```bash
sudo ufw allow http
```
```bash
sudo ufw allow https
```

Each time the console should answer with
```console
Rules updated
Rules updated (v6)
```
Turn on the firewall.
Now that SSH is allowed, you can safely switch it on:

## The firewall

```bash
sudo ufw enable
```

!!! warning "When you run the command"
    The console will warn you that existing connections may be cut off, and
    you have to agree by pressing ++y++ and ++enter++


```console
Command may disrupt existing ssh connections. Proceed with operation (y|n)? Y
Firewall is active and enabled on system startup
```
Check the status
```console
sudo ufw status verbose
```
```console
Status: active
Logging: on (low)
Default: deny (incoming), allow (outgoing), disabled (routed)
New profiles: skip

To                         Action      From
--                         ------      ----
22/tcp                     ALLOW IN    Anywhere
80/tcp                     ALLOW IN    Anywhere
443                        ALLOW IN    Anywhere
22/tcp (v6)                ALLOW IN    Anywhere (v6)
80/tcp (v6)                ALLOW IN    Anywhere (v6)
443 (v6)                   ALLOW IN    Anywhere (v6)
```


!!! info "What it means"
    Deny incoming: everything that comes into your server and is not port 22, 80 or 443 is blocked automatically.

    Allow outgoing: your server can go out on any port (for example, to download updates).

## Setting the default policy
These commands explicitly set the rule "block everything incoming, allow outgoing" (ufw usually does this anyway): <br>
```bash
sudo ufw default deny incoming
```
```bash
sudo ufw default allow outgoing
```

!!! warning
    The order of the rules matters: allow SSH (22) first and only then run `ufw enable`, or you will lock yourself out of SSH. To undo it, from the VM's console (the VirtualBox window): `sudo ufw disable`.

## Viewing the rules with numbers
```bash
sudo ufw status numbered
```
```console
Status: active

     To                         Action      From
     --                         ------      ----
[ 1] 22/tcp                     ALLOW IN    Anywhere
[ 2] 80/tcp                     ALLOW IN    Anywhere
[ 3] 443/tcp                    ALLOW IN    Anywhere
[ 4] 22/tcp (v6)                ALLOW IN    Anywhere (v6)
[ 5] 80/tcp (v6)                ALLOW IN    Anywhere (v6)
[ 6] 443/tcp (v6)               ALLOW IN    Anywhere (v6)
```

## Checking from the host
The allowed port (SSH) works: <br>
```bash
ssh k@192.168.56.10
```
A port that is not allowed (for example 8080) is blocked: <br>
```bash
timeout 3 bash -c 'echo > /dev/tcp/192.168.56.10/8080' && echo open || echo blocked
```
```console
blocked
```
This confirms the task's result: the firewall is active and only ports 22, 80 and 443 are open.
