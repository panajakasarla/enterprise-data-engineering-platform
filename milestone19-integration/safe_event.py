"""Allowlist operational metadata; never forward raw validation reports."""
import json
import sys
import uuid


def sanitize(event):
    if not isinstance(event, dict):
        raise ValueError('expected object')
    run_id = str(uuid.UUID(event['run_id']))
    code = event['exit_code']
    duration = event['duration_ms']
    if type(code) is not int or code not in (0, 1, 2):
        raise ValueError('invalid exit code')
    if type(duration) is not int or duration < 0:
        raise ValueError('invalid duration')
    return dict(run_id=run_id, event='csv_publication', exit_code=code,
                status={0: 'published', 1: 'rejected', 2: 'error'}[code],
                duration_ms=duration)


def main():
    try:
        print(json.dumps(sanitize(json.load(sys.stdin))))
    except (ValueError, TypeError, KeyError, AttributeError):
        print('invalid execution event', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
