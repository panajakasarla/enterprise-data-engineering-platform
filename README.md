# Enterprise Data Engineering Platform

A Python CSV batch pipeline demonstrating schema contracts, data quality gates, atomic local publication, scheduler-compatible execution, and secure operational metadata.

## Quick start

From the repository root with Python 3.11 or 3.12:

```sh
python -m unittest test_release_check -v
python release_check.py
```

The release check runs schema tests, integrated tests and the synthetic publication demo in order. It stops on failure. Exit codes: 0 success, 1 failed gate, 2 timeout or launch error. Each gate has a 180-second timeout.

## Architecture and documentation

CSV input -> schema contract -> quality gate -> atomic publication -> secure execution metadata.

- [Schema contract](milestone18-schema-contract/README.md)
- [Integrated pipeline](milestone19-integration/README.md)
- [Secure runner](milestone19-integration/README-secure-run.md)
- [Synthetic demo](milestone19-integration/README-demo.md)

This is a local filesystem portfolio project, not a deployed cloud service. Run all release gates before merging; remote CI and cloud deployment require separate verification. The release checker does not roll back prior publication or guarantee termination of descendant processes.

## Continuous release validation

Run `python release_ci.py` from a complete repository checkout. It tests the release checker and CI entry point, then runs all release gates. The GitHub Actions workflow `release-validation.yml` runs this command on Python 3.11 and 3.12 for pull requests targeting main. It uses read-only repository permissions and no cloud credentials. Exit codes: 0 success, 1 failed command, 2 launch error or timeout. Each command has a 600-second timeout; the CI job has a 12-minute limit. A green run is required for release review, but branch protection must be configured separately.
