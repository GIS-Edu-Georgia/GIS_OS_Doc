# Command reference

| Command | What it does |
|---|---|
| `ip -br addr`, `ip route` | interfaces and routes |
| `networkctl status IF` | interface state and DHCP |
| `ipcalc -n -b A/P` | subnet calculation |
| `dig NAME TYPE`, `nslookup NAME` | DNS lookup |
| `resolvectl status` | the real DNS server |
| `getent hosts NAME` | what the system returns (including `/etc/hosts`) |
| `ping -c 4 [-s 1400] IP` | reachability, loss, RTT |
| `traceroute NAME` | path to the target |
| `ss -tlnp`, `ss -ulnp` | listening TCP/UDP sockets |
| `ss -tnp state established` | established connections |
| `nc -zv IP PORT` | is the port open |
| `python3 -m http.server` | simple web server |
| `curl -i`, `-I`, `-L`, `-o`, `-w` | HTTP requests |
| `systemctl`, `journalctl -u` | service and its log |
| `tar -czf`, `-tzf`, `-xzf` | archive |
