# Secure publication acceptance tests

Run from `milestone19-integration` with Python 3.11+:

```bash
python -m unittest discover -v
python -m unittest test_secure_e2e -v
```

Four acceptance tests launch the real secure runner and publication CLI with temporary CSV files. They check success, duplicate rejection, missing input and invalid contract, including destination preservation, exit codes, UUID and allowlisted JSON output. No cloud services or dependencies are needed. The 15-second outer test timeout bounds each invocation; the production timeout remains 300 seconds. Timeout rollback, concurrent writers, remote CI and cloud deployment are not covered. The local suite was reconstructed from milestones 24 and 26; verify against the GitHub branch before merging.
