# Error catalog

| What happened | How we noticed | Fix |
|---|---|---|
| `Go ` typed as text in vim | `cat -n`, line 4 | `Esc`, `4G`, `0`, `dw`, `:wq` |
| `:%s` was not saved | `grep -c test` still `5` | run `:%s/test/production/g`, `:wq` again |
| saved instead of `:q!` | `diff`: `< shop=broken` | `cp` from the copy |
| literal `<PID>` | `syntax error near unexpected token` | the number, without brackets |
| wrong keyboard layout when typing `exit` | `command not found` | switch layout, type `exit` |
| screen cleared after `top` | text disappeared | `history`, or `top -b -n 1` |
| `journalctl --since` empty | `-- No entries --` | not an error, check the time window |
| `[1]+ Terminated sleep 600` | appeared after another command | notice about an old background job |
