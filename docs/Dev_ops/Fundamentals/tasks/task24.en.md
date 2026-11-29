# Task 24 — Disaster Recovery Test

## 1. Backup: archiving the data (on the old server)

Let's assume we have a standard application (e.g. a website) for which we need the files, the configuration and the database.

**a) Archiving the configuration and the files.** Let's use the tar command, which bundles /var/www/html (the files) and /etc/nginx (the configuration) into one archive:
```Bash
sudo tar -cvzf full_backup.tar.gz /var/www/html /etc/nginx /etc/systemd/system/myapp.service
```

**b) Exporting the database (MySQL/MariaDB).** Let's use mysqldump to put the database into one .sql file:
```bash
sudo mysqldump -u root -p my_database_name > db_backup.sql
```

## 2. Transfer: moving the data to the new VM

Let's use scp (Secure Copy) to send the files from the old server to the new one:
```bash
scp full_backup.tar.gz db_backup.sql username@NEW_SERVER_IP:/home/username/
```

## 3. Restore: recovery (on the new VM)

Now let's move to the new server and start the "resuscitation".

**a) Restoring the files.** Extract the archive into its places:
```bash
sudo tar -xvzf full_backup.tar.gz -C /
```
(Note: `-C /` means that the files are put back in their original paths, e.g. /etc/nginx.)

**b) Importing the database.** First we create an empty database, then we pour the data into it:
```bash
mysql -u root -p -e "CREATE DATABASE my_database_name;"
mysql -u root -p my_database_name < db_backup.sql
```

**c) Restarting the services.** Since we changed the configuration, the system has to see it:
```bash
sudo systemctl daemon-reload
sudo systemctl restart nginx
sudo systemctl restart myapp.service
```

## 4. Verification

After the restore we have to make sure that everything works:

- **Ports:** `ss -tunlp` (see whether the needed ports came up).
- **Logs:** `journalctl -u nginx` (see whether it has errors).
- **Web:** open the new VM's IP in the browser.

Documenting the result:

| Component | Status | Method |
|---|---|---|
| Files | ✅ restored | Tar archive |
| Configs | ✅ restored | Tar extraction to /etc |
| Database | ✅ restored | MySQL dump/import |
| App Status | ✅ Running | Systemctl check |

```console
k@devserver:~$ sudo tar -cvzf full_backup.tar.gz /var/www/html /etc/nginx /etc/systemd/system/myapp.service
tar: Removing leading `/' from member names
/var/www/html/
/var/www/html/index.html
tar: Removing leading `/' from hard link targets
/var/www/html/index.nginx-debian.html
/etc/nginx/
/etc/nginx/modules-enabled/
/etc/nginx/uwsgi_params
/etc/nginx/mime.types
/etc/nginx/sites-enabled/
/etc/nginx/sites-enabled/docker-proxy
/etc/nginx/sites-available/
/etc/nginx/sites-available/default
/etc/nginx/sites-available/docker-proxy
/etc/nginx/snippets/
/etc/nginx/snippets/snakeoil.conf
/etc/nginx/snippets/fastcgi-php.conf
/etc/nginx/scgi_params
/etc/nginx/ssl/
/etc/nginx/ssl/server.crt
/etc/nginx/ssl/server.key
/etc/nginx/modules-available/
/etc/nginx/fastcgi_params
/etc/nginx/koi-utf
/etc/nginx/nginx.conf
/etc/nginx/koi-win
/etc/nginx/win-utf
/etc/nginx/fastcgi.conf
/etc/nginx/proxy_params
/etc/nginx/conf.d/
tar: /etc/systemd/system/myapp.service: Cannot stat: No such file or directory
tar: Exiting with failure status due to previous errors
```

## Backing up the PostgreSQL database (on the old server)
In Postgres we use the pg_dump command. It creates an SQL file that contains every instruction needed to restore the database.

```bash
sudo -u postgres pg_dump database_name > db_backup.sql
```

- `-u postgres`: we run the command as the postgres user.
- `database_name`: write your database's real name.

If you want to archive all the databases, roles and configuration at once:

```Bash
sudo -u postgres pg_dumpall > full_postgres_backup.sql
```
```console
k@devserver:~$ sudo -u postgres pg_dump kutaisi_db > db_backup.sql
```

```bash
sudo -u postgres pg_dumpall > full_postgres_backup.sql
```

## Moving the database from one VM to another, and restoring it

```bash
scp ./db_backup.sql k@192.168.56.102:/home/k/
```

```console
k@devserver:~$ scp /home/ubuntu/db_backup.sql k@192.168.56.102:/home/k/
scp: stat local "/home/ubuntu/db_backup.sql": No such file or directory
k@devserver:~$ ^C
k@devserver:~$ find ~ -name "db_backup.sql" 2>/dev/null
/home/k/db_backup.sql
k@devserver:~$ scp ./db_backup.sql k@192.168.56.102:/home/k/
The authenticity of host '192.168.56.102 (192.168.56.102)' can't be established.
ED25519 key fingerprint is SHA256:eBJS0fVtN6LSkHIAMom2t3hxQ+SNE7Jqp8s3mGr44ds.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? Y
Please type 'yes', 'no' or the fingerprint: yes
Warning: Permanently added '192.168.56.102' (ED25519) to the list of known hosts.
k@192.168.56.102's password:
db_backup.sql  
```

Let's look at the directory:

```console
k@devopsrecovery:~$ ls
db_backup.sql
k@devopsrecovery:~$ ls -lh /home/k/db_backup.sql
-rw-rw-r-- 1 k k 2.3K Feb 11 08:22 /home/k/db_backup.sql
k@devopsrecovery:~$ sudo -u postgres psql database_name < /home/k/db_backup.sql
SET
SET
SET
SET
SET
 set_config
------------

(1 row)

SET
SET
SET
SET
SET
SET
CREATE TABLE
ERROR:  role "kapo" does not exist
CREATE SEQUENCE
ERROR:  role "kapo" does not exist
ALTER SEQUENCE
ALTER TABLE
COPY 2
 setval
--------
      2
(1 row)

ALTER TABLE
```

Let's create the role:
```bash
sudo -u postgres psql -c "CREATE ROLE kapo WITH LOGIN SUPERUSER PASSWORD 'your_password';"
```

Let's check the tables:
```bash
sudo -u postgres psql -d database_name -c "SELECT * FROM students;"
```

Now the server's files:
```bash
sudo tar -cvzf ~/app_files.tar.gz /var/www/html /etc/nginx
```

Let's send them over:
```bash
scp ~/app_files.tar.gz k@192.168.56.102:/home/k/
```

```console
k@devserver:~$ sudo tar -cvzf ~/app_files.tar.gz /var/www/html /etc/nginx
[sudo] password for k:
tar: Removing leading `/' from member names
/var/www/html/
/var/www/html/index.html
tar: Removing leading `/' from hard link targets
/var/www/html/index.nginx-debian.html
/etc/nginx/
/etc/nginx/modules-enabled/
/etc/nginx/uwsgi_params
/etc/nginx/mime.types
/etc/nginx/sites-enabled/
/etc/nginx/sites-enabled/docker-proxy
/etc/nginx/sites-available/
/etc/nginx/sites-available/default
/etc/nginx/sites-available/docker-proxy
/etc/nginx/snippets/
/etc/nginx/snippets/snakeoil.conf
/etc/nginx/snippets/fastcgi-php.conf
/etc/nginx/scgi_params
/etc/nginx/ssl/
/etc/nginx/ssl/server.crt
/etc/nginx/ssl/server.key
/etc/nginx/modules-available/
/etc/nginx/fastcgi_params
/etc/nginx/koi-utf
/etc/nginx/nginx.conf
/etc/nginx/koi-win
/etc/nginx/win-utf
/etc/nginx/fastcgi.conf
/etc/nginx/proxy_params
/etc/nginx/conf.d/
k@devserver:~$ scp ~/app_files.tar.gz k@192.168.56.102:/home/k/
k@192.168.56.102's password:
app_files.tar.gz 
```

### nginx
```bash
sudo apt install nginx
```
```bash
sudo systemctl restart nginx
```
