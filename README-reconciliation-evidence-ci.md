# Reconciliation evidence in CI

The existing synthetic smoke producer emits JSON for identical and modified CSV snapshots. The evidence gate independently validates both results and fails CI on missing, malformed or contradictory evidence. No row values are emitted.

Run from the repository root with Python 3.11 or 3.12:

```sh
python -m unittest test_reconcile_batch test_reconciliation_smoke test_reconciliation_report test_reconciliation_evidence_gate test_reconciliation_evidence_cli -v
python reconciliation_smoke.py > reconciliation-evidence.json
python reconciliation_evidence_gate.py < reconciliation-evidence.json
```

The workflow runs these commands on both Python versions. The gate expects the existing two-row synthetic fixture; it is not a general production reconciliation policy or proof of provenance. Remote CI and full repository regression tests are separate release checks.
