# Post-publication CSV reconciliation

The existing `milestone19-integration/publish_batch.py` validates a private snapshot and publishes accepted CSV bytes unchanged. This optional downstream check compares stable source and published snapshots using SHA-256 and logical CSV record counts (excluding the header). It reports only counts and match flags, not data values or hashes.

From the repository root, run `python reconcile_batch.py source.csv published.csv` after successful publication. Exit 0 means exact byte equality and matching row counts; 1 means mismatch; 2 means unreadable or malformed input. Run `python -m unittest test_reconcile_batch -v` for CLI regression tests.

Use immutable snapshots: concurrent changes between hashing and parsing can invalidate the result. This is not a semantic comparison of transformed datasets, a replacement for schema validation, or proof of provenance. It is not yet wired into the release workflow.
