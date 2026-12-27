# Release evidence verification

After downloading release.json from the release workflow, run `python verify_release_report.py release.json`. Exit 0 means a consistent passing report, 1 means a valid unsuccessful report, and 2 means missing or invalid evidence. Run `python -m unittest test_verify_release_report -v` for tests. This validates schema version 1 from release_artifact.py without third-party dependencies. It does not authenticate provenance, verify artifact freshness, or deploy anything. Use trusted artifacts from the intended commit and workflow.

The CLI regression test exercises missing, malformed, passing and failing reports using real subprocesses. Run the verifier after release generation and before deployment; do not treat a valid unsuccessful report as approval.

## CI enforcement

The release workflow tests the producer, verifier and their integration before generating evidence on Python 3.11 and 3.12. The verifier runs even after a failed generation step unless the job is cancelled. Missing, malformed or unsuccessful evidence fails the job; artifact upload still runs with 14-day retention. A successful report does not override a previous failed step. Run `python -m unittest test_release_evidence_integration -v` to exercise the producer/verifier contract using isolated synthetic child scripts for success, failure and timeout. These tests do not execute the full ETL pipeline or GitHub Actions itself.
