# Task 4 — SSH Configuration

## Bash commands
```bash
# installing and configuring the SSH server
systemctl status ssh
sudo apt update
sudo apt install openssh-server
sudo systemctl enable ssh
sudo systemctl start ssh
```
```bash
# firewall configuration
sudo ufw status
sudo ufw allow ssh
sudo ufw allow 22
```

## SSH Key Authentication 
It works on the "padlock and key" principle: on your computer (the host) you have the Private Key (the key), and on the server you put the Public Key (the padlock).


## MobaXterm SSH Key Generator
MobaXterm comes with a tool that does this. <br>

Open MobaXterm and choose in the menu: Tools -> MobaKeyGen (SSH key generator). <br>
Click the Generate button and move the mouse over the empty area (this is needed to create random <br> data).
When the key has been created: <br>
Public Key: copy the long text that appeared in the upper part of the window (it starts <br> with ssh-rsa).
Private Key: click Save private key and save it on your computer (e.g. my_key.ppk).  <br>Setting a passphrase is not required; you can skip it. <br>

key passphrase: ----

Public Key:
!!! example
    ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQCC004lHrwHeoubnDFDZFcZidF84h3dwYmafcgUaT5/x0/ <br> qGEtDR2wXlDeFVOsE60EaUu0OBVtlSlwKhqUuOuH4n9WFaVgJwZdpdyKyHCpBH/krULumPLu9DL5<br>+58b8L4Ok8uI72F2n+gkJpNrynDbd/9lW20G00hPyGEIEMDljQaMOrUz6QbiopDiuYmpRy4vSRy7 <br>+PPy7NVv5okiAmHczZeybi3vPYOkTVXhYmdQq9IHoOgRPkk4e6cMuJuQoa9kjPhgERdmuFmlJ12KM27xSVX+R <br> +E0GD1hXq9B4mnrE1ivsZcYqJFvOFrc9mhEqdFcvsO3EQNm1Xwkcxg0WXeUL rsa-key-20260210 <br>

## Adding the Public Key to the Ubuntu server
Now we have to "teach" the server your key. <br>

Log in to the server (with the password, for now) from MobaXterm.
Create a special directory and file:
```bash
mkdir -p ~/.ssh
```
```bash
chmod 700 ~/.ssh
```
!!! tip
    ++ctrl+x++ closes the open file <br>
    ++y++ confirms saving the changes <br>
    ++enter++ accepts the file name, and the file is closed <br>

Here you can put the key in
```bash
nano ~/.ssh/authorized_keys
```
Paste the text you copied from MobaKeyGen a moment ago. <br>
Save and exit. <br>
Give the file the correct permissions: <br>
```bash
chmod 600 ~/.ssh/authorized_keys
```

## Configuring MobaXterm
Now we have to tell MobaXterm to use your file when connecting to this server. <br>

In MobaXterm, right-click your session and choose Edit session. <br>
Go to the SSH settings tab. <br>
Tick Use private key. <br>
Click the blue icon and choose the .ppk file you saved in step 1. <br>
Click OK. <br>

## Configuring Electerm (Linux host)
Electerm uses its own SSH client and does not read the `~/.ssh/` folder automatically, so the key has to be set by hand. <br>

### 1. Creating the key on the host
```bash
ssh-keygen -t ed25519 -C "k@hostpc"
```
Press Enter at the prompts. This creates `~/.ssh/id_ed25519` (private) and `~/.ssh/id_ed25519.pub` (public). <br>

### 2. Copying the public key to the VM
```bash
ssh-copy-id k@192.168.56.10
```
Type the VM's password once. <br>

### 3. A bookmark in Electerm
1. Create a new bookmark.
2. **Host:** `192.168.56.10`, **Port:** `22`, **Username:** `k`.
3. Leave the password field empty.
4. In the **Private Key** field paste the contents of the private key (from `-----BEGIN OPENSSH PRIVATE KEY-----` to `-----END ...`):
   ```bash
   cat ~/.ssh/id_ed25519
   ```
5. Leave the passphrase empty if you did not set one when creating the key.
6. Save and click Connect.

!!! warning
    Never send the private key to anyone and never upload it to git. Only the `.pub` file is public.


## Checking
Close the current session and connect to the server again. <br>
If you did everything correctly, the server no longer asks for a password and lets you straight into the terminal. <br>

## Disabling password login

```bash
sudo nano /etc/ssh/sshd_config
```
Find these lines and change them like this: <br>
```text
PasswordAuthentication no
PubkeyAuthentication yes
PermitRootLogin no
```
- `PasswordAuthentication no` — password login is forbidden, key only
- `PubkeyAuthentication yes` — SSH key authentication is enabled
- `PermitRootLogin no` — logging in directly as the root user is forbidden

!!! warning
    Do this only after you have successfully tested logging in with the key, or you will lock yourself out of the server.

!!! tip
    On Ubuntu the files in the `/etc/ssh/sshd_config.d/` folder are read too, and `50-cloud-init.conf` can bring back `PasswordAuthentication yes`. So the clean way is a separate file: `sudo nano /etc/ssh/sshd_config.d/00-keys-only.conf`, with those three lines written into it. A `00-` name is read first and wins.

Check the configuration before restarting: <br>
```bash
sudo sshd -t
```

### Restarting SSH
```bash
sudo systemctl restart ssh
```
