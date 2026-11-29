# Self-check (answer first, without the answers)

1. Which is the client and which the server when you log in with `ssh`? Where does the command run?
2. Which key must you never share, and why?
3. What does `ssh-keygen -lf` give you?
4. How do `>` and `>>` differ?
5. What does `mkdir -p a/{b,c}/d` do?
6. Why does a dot in front of the name not protect a `.env` file?
7. What does `-rw-r-----` mean, and what number is it?
8. Why did `cd secret-dir` fail, although `ls secret-dir` worked?
9. Are `report.txt` and `Report.txt` one file? Why?
10. Why do we put `"final report.txt"` in quotes?
11. What does `cp -r a b` do, and what does `mv a b` do?
12. Why is `grep -r "ERROR"` not enough to pick out the real errors?
13. What does `awk '$2=="ERROR"' f` do?
14. What does `|` do? Describe `awk ... | sort | uniq`.
15. What does `sed -i 's/^PORT=.*/PORT=9090/' f` do?
16. What is the difference between `rmdir` and `rm -r`, and why is making a copy first important?
17. What does `current -> releases/v2` mean, and how do you switch to v1?
18. Why does the existence of a link not prove that its target exists?
19. What do `tar -czf`, `tar -tzf` and `tar -xzf` do?
20. How did you prove that the restored file is identical to the original?
21. Why is `chmod 777` not used?
22. How do compression, an archive and a backup differ?
23. Where does the `scp` command run (on the client or the server), and why?
24. Why is the existence of a file not enough to confirm a correct result? (The example of the links.)

The **answers** are below (6a). Say your answer first, then compare.


# Answers to the self-check questions

**How to use them:** read the question, **cover the answer**, say it in your own words, then compare. Mark the ones you could not answer and go over them again.

**1. Which is the client and which the server? Where does the command run?**
Client = your computer, server = the VM. The command **runs on the server**; only the result comes back to the client over the SSH session.

**2. Which key must you never share, and why?**
**The private one**. Whoever has it can log in to the server as you. The public one can safely be handed over and sits on the server.

**3. What does `ssh-keygen -lf` give you?**
The key's **fingerprint** (a short code). We compare it to make sure that the key recorded on the server is exactly the one I created.

**4. How do `>` and `>>` differ?**
`>` **overwrites** (the old content is lost), `>>` **appends to the end** (the old content stays).

**5. What does `mkdir -p a/{b,c}/d` do?**
It creates `a/b/d` and `a/c/d`. `-p` creates the parents too and does not complain about existing ones.

**6. Why does a dot in front of the name not protect a `.env` file?**
The dot only tells a plain `ls` not to show it. `ls -a` or `cat .env` still shows it. The protection is **permissions**.

**7. What does `-rw-r-----` mean, and what number is it?**
Owner `rw-` (read + write), group `r--` (read only), others `---` (nothing). The number is **`640`**.

**8. Why did `cd secret-dir` fail, although `ls secret-dir` worked?**
On a directory `r` = listing the names (`ls` worked), `x` = **entering** (`cd` failed because `x` was missing).

**9. Are `report.txt` and `Report.txt` one file?**
No. Linux is **case-sensitive**; these are two different files.

**10. Why do we put `"final report.txt"` in quotes?**
A space is a separator for the shell. Without quotes it would see two different names (`final` and `report.txt`).

**11. What does `cp -r a b` do, and what does `mv a b` do?**
`cp -r` copies the directory (the original **stays**). `mv` **moves** or renames it (it **disappears** from the source).

**12. Why is `grep ERROR` not enough to pick out the real errors?**
`grep` searches anywhere in the line, so it would also catch the INFO line whose message contains `ERROR`. We check the **level field**: `awk '$2=="ERROR"'`.

**13. What does `awk '$2=="ERROR"' f` do?**
It keeps only the lines where the **second field** (the level) is `ERROR`.

**14. What does `|` do? Describe `awk ... | sort | uniq`.**
`|` passes one command's output to another as its input. `awk` extracts the services → `sort` sorts them → `uniq` removes the repeats (the result: `api`, `db`).

**15. What does `sed -i 's/^PORT=.*/PORT=9090/' f` do?**
It replaces, **in place** in the file, the line that starts with `PORT=` with the new `PORT=9090`. It does not create the file afresh.

**16. How do `rmdir` and `rm -r` differ, and why is making a copy first important?**
`rmdir` deletes only an **empty** directory, `rm -r` one with contents too. Deleting in the terminal is **final**, there is no recycle bin, so make a copy first.

**17. What does `current -> releases/v2` mean, and how do you switch to v1?**
`current` is a symbolic link that points to `releases/v2`. Switching: `ln -sfn releases/v1 current`.

**18. Why does the existence of a link not prove that its target exists?**
A link is only a **path** and does not check its target. `current -> releases/v9` exists itself, but `v9` does not, so the link is broken.

**19. What do `tar -czf`, `tar -tzf` and `tar -xzf` do?**
`-czf` creates a compressed archive, `-tzf` lists the contents **without extracting**, `-xzf` extracts.

**20. How did you prove that the restored file is identical to the original?**
Before deleting it, I **recorded its fingerprint** with `sha256sum`, deleted the file, **restored it from the archive**, and `sha256sum -c` printed **OK**, i.e. it is the same byte for byte. (Copy = the archive; fingerprint = a short code for comparison.)

**21. Why is `chmod 777` not used?**
It gives everyone read, write and delete. Anyone could damage the data. The rule is **only the necessary permission**.

**22. How do compression, an archive and a backup differ?**
Compression (`gzip`) **makes a file smaller**. An archive (`tar`) **combines** many files. A backup is a **protected copy in another place** from which you can restore.

**23. Where does the `scp` command run, and why?**
**On the client**, because the client starts the transfer (the `linuxlab` alias is only in the client's `~/.ssh/config`).

**24. Why is the existence of a file not enough to confirm a correct result?**
We check **the count, the contents, the permissions and the links**. In our checklist `world-writable` was `3` at first (a false alarm caused by the symbolic links), and only the **comparison of "actual vs expected"** revealed it.

---

**Previous:** [Defence](defense.md) · **Next:** [Quiz](../quiz.md)
