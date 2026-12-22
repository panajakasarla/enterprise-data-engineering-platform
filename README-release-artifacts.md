# Release evidence artifacts

Run `python -m unittest test_release_artifact` from the repository root.
Run `python release_artifact.py --output reports/release.json` to execute the existing release gates and save a JSON report. Exit status is zero only when validation succeeds. The report contains status, child exit code, schema version and elapsed seconds; child logs are not included in the artifact but remain visible in the console.

The release workflow uploads separate Python 3.11 and 3.12 artifacts even after a failed validation step. Open the Actions run and select the corresponding artifact. Retention is 14 days. A canceled job, failed setup, or failed report write may leave no artifact. The wrapper has a 660-second timeout and the job has a 15-minute limit; this is not a guarantee of descendant process cleanup.

Apply these files to the release branch, replacing the existing release-validation workflow. No cloud credentials are needed for the wrapper tests.
