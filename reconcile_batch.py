"""Compare source and published CSV snapshots without logging row contents."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


def profile(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(65536), b''):
            digest.update(chunk)
    with Path(path).open(encoding='utf-8', newline='') as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader, None)
        if not header:
            raise ValueError('missing header')
        count = 0
        for row in reader:
            if len(row) != len(header):
                raise ValueError('invalid row width')
            count += 1
    return count, digest.hexdigest()


def reconcile(source, published):
    left, right = profile(source), profile(published)
    return {'source_rows': left[0], 'published_rows': right[0],
            'bytes_match': left[1] == right[1], 'passed': left == right}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source')
    parser.add_argument('published')
    args = parser.parse_args()
    try:
        report = reconcile(args.source, args.published)
    except (OSError, ValueError, csv.Error):
        print(json.dumps({'passed': False, 'error': 'invalid_or_unreadable_csv'}))
        return 2
    print(json.dumps(report))
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
