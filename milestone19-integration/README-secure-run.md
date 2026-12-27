# Secure publication entry point

From milestone19-integration on the safe-events feature branch, run:

```bash
python run_secure.py input.csv curated.csv contract.json --required amount --key id
python -m unittest test_secure -v
```

The wrapper invokes the existing publication CLI, discards both child output streams, and emits only UUID, fixed event name, status, exit code and elapsed milliseconds. Exit codes 0/1/2 mean published/rejected/error. Unexpected codes, launch failures and a 300-second timeout map to 2. A timeout does not guarantee rollback if publication already occurred. Arguments may still be visible in the OS process list; do not pass secrets. Diagnostic output is deliberately unavailable in this mode. Tests mock the child process; full pipeline integration and remote CI remain to be verified. No external dependencies.
