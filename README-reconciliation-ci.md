# CSV reconciliation CI gate

A dedicated GitHub Actions workflow runs the existing reconciliation CLI tests and a synthetic smoke gate on Python 3.11 and 3.12. The smoke gate checks both an exact copy and a same-row-count value change, failing if either outcome is incorrect. Only counts and flags are printed.

From the repository root:

```sh
python -m unittest test_reconcile_batch test_reconciliation_smoke -v
python reconciliation_smoke.py
```

The workflow runs on pull requests targeting main or manual dispatch. It does not modify the existing release workflow or deploy data. To enforce this check before merging, configure it as a required status check. Synthetic snapshots do not exercise the actual publication pipeline; use stable snapshots for operational reconciliation.
