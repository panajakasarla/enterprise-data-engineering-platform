# Release execution evidence

From a complete repository checkout, run `python release_evidence.py` to execute the existing CI entry point and print a final JSON record with schema version, status, exit code and elapsed seconds. Earlier subprocess output remains visible; this is not a log redaction tool. The wrapper returns 0 on success and 1 otherwise; the JSON retains the child exit code. Timeout and launch errors use code 2 in the record. The outer timeout is 660 seconds and does not guarantee descendant termination.

Run `python -m unittest test_release_evidence -v` to test real subprocess success/failure and simulated timeout/launch errors. This optional wrapper does not change the existing workflow or branch protection. Next: collect the JSON as a CI artifact with commit provenance.
