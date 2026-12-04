# Defense prep

Be ready to show and explain:

1. The difference between `:wq` and `:q!`.
2. What `640` and `770` mean, and why `labguest` cannot get in.
3. Why `usermod -aG` and not `-G`.
4. `active` versus `enabled`.
5. The order for diagnosing a broken service: `status`, `journalctl`, fix, `daemon-reload`, `restart`.
6. Which machine `127.0.0.1` tests.
7. How you proved the backup can be restored.

**"What was hard for you?"** Pick a real case of your own and answer in three parts: what happened, how you noticed, what you did.

## Cleanup (only after submitting)

Restoring the VirtualBox snapshot is the safest way. You can also remove the training resources by hand, but that is **irreversible**, so keep the backup first.
