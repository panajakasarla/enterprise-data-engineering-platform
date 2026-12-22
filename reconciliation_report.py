"""Validate reconciliation evidence before downstream consumption."""
import argparse
import json
from pathlib import Path


def validate(report):
    if not isinstance(report, dict):
        raise ValueError('expected object')
    for key in ('source_rows', 'published_rows'):
        if type(report.get(key)) is not int or report[key] < 0:
            raise ValueError('invalid row count')
    for key in ('bytes_match', 'passed'):
        if type(report.get(key)) is not bool:
            raise ValueError('invalid status')
    expected = report['bytes_match'] and report['source_rows'] == report['published_rows']
    if report['passed'] != expected or (report['bytes_match'] and report['source_rows'] != report['published_rows']):
        raise ValueError('inconsistent evidence')
    return expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    args = parser.parse_args()
    try:
        passed = validate(json.loads(args.report.read_text(encoding='utf-8')))
    except (OSError, ValueError):
        print('invalid reconciliation evidence')
        return 2
    print('reconciliation passed' if passed else 'reconciliation failed')
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
