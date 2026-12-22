# Milestone 24: safe operational events

From `milestone19-integration`, use Python 3.11+:

```bash
set -o pipefail
python run_observed.py input.csv curated.csv contract.json --required amount --key id | python safe_event.py
python -m unittest discover -v
```

The filter emits only a canonical UUID, fixed event name, validated exit code,
derived status and nonnegative integer duration. Raw reports, paths and arbitrary
fields are discarded. Invalid events fail closed with a generic stderr message.
Bash pipefail preserves a failed upstream pipeline even if filtering succeeds.
The filter itself returns 0 for a valid event, including rejected batches.
Do not separately ship raw upstream stdout or stderr to centralized logging.
This is an opt-in local filter, not a deployed monitoring service or a guarantee
of anonymization. No third-party dependencies are needed.
