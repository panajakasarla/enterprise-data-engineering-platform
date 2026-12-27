"""Run a synthetic reconciliation smoke gate; never emit row values."""
import json
import tempfile
from pathlib import Path
from reconcile_batch import reconcile


def main():
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / 'source.csv'
        target = Path(directory) / 'target.csv'
        source.write_bytes(b'id,value\n1,alpha\n2,beta\n')
        target.write_bytes(source.read_bytes())
        matching = reconcile(source, target)
        target.write_bytes(b'id,value\n1,alpha\n2,changed\n')
        changed = reconcile(source, target)
        passed = (matching['passed'] is True and matching['source_rows'] == 2
                  and matching['published_rows'] == 2 and changed['passed'] is False
                  and changed['bytes_match'] is False and changed['published_rows'] == 2)
        print(json.dumps({'passed': passed, 'matching': matching, 'changed': changed}))
        return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
