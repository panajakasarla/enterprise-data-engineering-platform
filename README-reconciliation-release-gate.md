# Reconciliation release gate

Run `python reconciliation_release_gate.py --timeout 30` from the repository root. The synthetic producer and evidence validator must both succeed. Each subprocess has a configurable deadline; invalid deadlines exit 2, execution failures exit 1, success exits 0. Captured output is not printed. This check is intended for small synthetic reports, not production datasets.

Run `python -m unittest test_reconciliation_release_gate -v` to exercise success, failure and timeout cases. The Python API propagates timeout exceptions; the CLI fails closed. No third-party dependencies are required.
