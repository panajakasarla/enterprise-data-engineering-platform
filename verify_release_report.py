"""Validate release evidence before using it as a deployment gate."""
import argparse
import json
import math
from pathlib import Path


def validate(report):
    if not isinstance(report, dict) or type(report.get('schema_version')) is not int or report['schema_version'] != 1:
        raise ValueError('Unsupported report schema')
    code = report.get('exit_code')
    duration = report.get('duration_seconds')
    if type(code) is not int or type(duration) not in (int, float) or not math.isfinite(duration) or duration < 0:
        raise ValueError('Invalid execution metadata')
    status = report.get('status')
    if status not in ('passed', 'failed', 'timeout', 'launch_error'):
        raise ValueError('Unknown status')
    if (status == 'passed') != (code == 0) or (status in ('timeout', 'launch_error') and code != 2):
        raise ValueError('Inconsistent status and exit code')
    return status == 'passed'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    args = parser.parse_args()
    try:
        passed = validate(json.loads(args.report.read_text(encoding='utf-8')))
    except (OSError, ValueError, OverflowError):
        print('Invalid or missing release evidence')
        return 2
    print('Release passed' if passed else 'Release did not pass')
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
