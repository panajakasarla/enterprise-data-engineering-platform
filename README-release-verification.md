# Release evidence verification

After downloading release.json from the release workflow, run `python verify_release_report.py release.json`. Exit 0 means a consistent passing report, 1 means a valid unsuccessful report, and 2 means missing or invalid evidence. Run `python -m unittest test_verify_release_report -v` for tests. This validates schema version 1 from release_artifact.py without third-party dependencies. It does not authenticate provenance, verify artifact freshness, or deploy anything. Use trusted artifacts from the intended commit and workflow. CI integration is a subsequent step.

The CLI regression test exercises missing, malformed, passing and failing reports using real subprocesses. Run the verifier after release generation and before deployment; do not treat a valid unsuccessful report as approval.
