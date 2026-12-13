# ბრძანებების ცნობარი

| ბრძანება | რას აკეთებს |
|---|---|
| `ip -br addr`, `ip route` | ინტერფეისები და მარშრუტები |
| `networkctl status IF` | ინტერფეისის მდგომარეობა და DHCP |
| `ipcalc -n -b A/P` | subnet-ის გამოთვლა |
| `dig NAME TYPE`, `nslookup NAME` | DNS ძებნა |
| `resolvectl status` | რეალური DNS სერვერი |
| `getent hosts NAME` | რას აბრუნებს სისტემა (`/etc/hosts`-ის ჩათვლით) |
| `ping -c 4 [-s 1400] IP` | კავშირი, დანაკარგი, RTT |
| `traceroute NAME` | გზა მიზნამდე |
| `ss -tlnp`, `ss -ulnp` | მოსმენადი TCP/UDP სოკეტები |
| `ss -tnp state established` | დამყარებული კავშირები |
| `nc -zv IP PORT` | ღიაა თუ არა პორტი |
| `python3 -m http.server` | მარტივი ვებსერვერი |
| `curl -i`, `-I`, `-L`, `-o`, `-w` | HTTP მოთხოვნები |
| `systemctl`, `journalctl -u` | სერვისი და მისი ლოგი |
| `tar -czf`, `-tzf`, `-xzf` | არქივი |
