"""Validate both positive and negative reconciliation smoke evidence."""
import json
import sys
from reconciliation_report import validate


def check(report):
    if not isinstance(report, dict) or report.get('passed') is not True:
        return False
    try:
        return (validate(report['matching']) is True
                and validate(report['changed']) is False
                and all(report[k]['source_rows'] == report[k]['published_rows'] == 2
                        for k in ('matching', 'changed')))
    except (KeyError, ValueError):
        return False


if __name__ == '__main__':
    try:
        ok = check(json.load(sys.stdin))
    except ValueError:
        ok = False
    print('smoke evidence accepted' if ok else 'smoke evidence rejected')
    sys.exit(0 if ok else 1)
