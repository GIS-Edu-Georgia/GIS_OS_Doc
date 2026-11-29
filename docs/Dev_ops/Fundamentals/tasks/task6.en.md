# Task 6 — User and Permission Management

## Creating the users

Creating developer: 
```bash
sudo adduser developer
```

Creating deploy: 
```bash
sudo adduser deploy
```

!!! tip "User details"
    While adding the user, the console itself asks you to fill in extra details.
    You can safely skip them.


```console
k@devserver:~$ sudo adduser developer
info: Adding user `developer' ...
info: Selecting UID/GID from range 1000 to 59999 ...
info: Adding new group `developer' (1001) ...
info: Adding new user `developer' (1001) with group `developer (1001)' ...
info: Creating home directory `/home/developer' ...
info: Copying files from `/etc/skel' ...
New password:
Retype new password:
passwd: password updated successfully
Changing the user information for developer
Enter the new value, or press ENTER for the default
        Full Name []:
        Room Number []:
        Work Phone []:
        Home Phone []:
        Other []:
Is the information correct? [Y/n] Y
info: Adding new user `developer' to supplemental / extra groups `users' ...
info: Adding user `developer' to group `users' ...


k@devserver:~$ sudo adduser deploy
info: Adding user `deploy' ...
info: Selecting UID/GID from range 1000 to 59999 ...
info: Adding new group `deploy' (1002) ...
info: Adding new user `deploy' (1002) with group `deploy (1002)' ...
info: Creating home directory `/home/deploy' ...
info: Copying files from `/etc/skel' ...
New password:
Retype new password:
passwd: password updated successfully
Changing the user information for deploy
Enter the new value, or press ENTER for the default
        Full Name []:
        Room Number []:
        Work Phone []:
        Home Phone []:
        Other []:
Is the information correct? [Y/n]
info: Adding new user `deploy' to supplemental / extra groups `users' ...
info: Adding user `deploy' to group `users' ...
```

## Setting the permissions

!!! info "The sudo group"
    In Ubuntu a user gets sudo rights by being added to the sudo group.

Give developer the rights (here -aG means "Add to Group").
```bash
sudo usermod -aG sudo developer
``` 
!!! warning "Without sudo"
    We give the deploy user nothing; it automatically stays an ordinary user without sudo.

## Testing

Testing developer's sudo rights <br>

Switch the user in bash
```bash
su - developer
```
In the console the developer user should look like this, <br>
on the host devserver (after the @): <br>
developer@devserver:~$ 
```console
Password:
To run a command as administrator (user "root"), use "sudo <command>".
See "man sudo_root" for details.
```

Run a command that needs root rights
```bash
sudo apt update
```
```console
[sudo] password for developer:
Hit:1 http://security.ubuntu.com/ubuntu noble-security InRelease
Hit:2 http://ge.archive.ubuntu.com/ubuntu noble InRelease
Hit:3 http://ge.archive.ubuntu.com/ubuntu noble-updates InRelease
Hit:4 http://ge.archive.ubuntu.com/ubuntu noble-backports InRelease
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
2 packages can be upgraded. Run 'apt list --upgradable' to see them.
developer@devserver:~$

```

!!! warning "The deploy user"
    deploy does not have the right

Switch the user
```bash
k@devserver:~$ su - deploy
```
```console
Password:
```

Test it 
```bash
sudo apt update
```

```bash
[sudo] password for deploy:
deploy is not in the sudoers file.
```
!!! tip "The magic word"
    To return to your standard user, use exit
