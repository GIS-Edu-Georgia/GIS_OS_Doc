# Defence (Task 42): short model answers

The lecturer will pick a few tasks, ask you to **show the result** and to **repeat a small part**. Build your answers **on your own files and actions**.

| Topic | Short answer |
|---|---|
| A command and its options | the name + what it does + each option (`-r` recursive, `-a` hidden too, `-p` the parents too, `-n` do not overwrite) |
| Client, server, SSH session | the client starts, the server executes; an SSH session is an encrypted connection through which the commands travel |
| Public / private key | the public one is on the server (`authorized_keys`), the private one stays on the client and **is never given to anyone** |
| Absolute / relative path | absolute from `/`, works anywhere; relative from the current directory |
| Copy / move / delete | `cp` copies (the original stays), `mv` moves, `rm` deletes for good (there is no bin) |
| Searching by name / by contents | `find` searches names, `grep -r` searches contents |
| Filtering and checking a log | `awk '$2=="ERROR"'`; checking the total: INFO+WARN+ERROR = all lines |
| File and directory permissions | on a file `x` = execute; on a directory `x` = enter, `r` = see the names |
| Symbolic link | a pointer to a target; a broken link = the target no longer exists; fix it with `ln -sfn` |
| Backup and restore | `tar -czf` to create, `tar -tzf` to check, `sha256sum -c` as proof |
| dev / staging / prod | development / rehearsal / real; kept separate for safety |
| What you found hard | e.g. mixing up client and server, running `>>` twice, the false alarm about links |

**A tip for the defence:** if the lecturer asks you to repeat something, first **`pwd` and `ls`**, then the command. Say out loud what you are doing and why.

# Before submitting: the final checklist

- [ ] every line of `reports/checklist.txt` matches the expected value
- [ ] `current` points to `releases/v2`
- [ ] `HANDOVER.txt` in your own words, all six parts
- [ ] `notes.txt` has each day's difficulty and how you solved it
- [ ] the archive `FIRSTNAME-LASTNAME-linux-week1.tar.gz` has **your** name and is outside `linux-week1`
- [ ] I extracted the archive into an empty directory and checked it (hidden files, links)
- [ ] the private key from `.ssh` and passwords are **nowhere** in the submitted material
- [ ] I can explain every command (equivalent to chapters 5 and 6 of this guide)
- [ ] screen sharing for the defence has been tested

# Appendix: the numbers we got in our lab

| What | Value |
|---|---|
| Documents | 30 (10 / 10 / 10) |
| Hidden documents | 3 |
| Log lines | 31 each, 93 in total |
| INFO / WARN / ERROR | 63 / 15 / 15 |
| ERRORs per environment | 5 |
| `errors.log` / `prod-errors.log` | 15 / 5 |
| `warn-error.log` | 30 |
| Services | `api`, `db` |
| Archive size (`week1-backup.tar.gz`) | 2753 bytes |
| `current` | `releases/v2` |

---

**Previous:** [Error catalogue](errors.md) · **Next:** [Self-check](self-check.md)
