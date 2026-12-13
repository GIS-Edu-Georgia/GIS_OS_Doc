# Error catalog

| What happened | Message | Fix |
|---|---|---|
| variable missing in a new session | `$D: ambiguous redirect` | set `D=...` again |
| literal `<PID>` or `<29118>` | `No such file` / `syntax error` | the number only |
| manual server left running | `Errno 98 Address already in use` | `ss` → `ps` → `kill` your own process |
| `curl` progress table | `% Total % Received ...` | not an error; `-sS` hides it |
| `nc` answer not saved | empty file | `2>&1` |
