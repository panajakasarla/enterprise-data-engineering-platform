"""Run release validation and persist metadata, independently of child output."""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path


def run(root, output, timeout=660):
    start = time.monotonic()
    try:
        code = subprocess.run([sys.executable, 'release_ci.py'], cwd=root,
                              timeout=timeout).returncode
        status = 'passed' if code == 0 else 'failed'
    except subprocess.TimeoutExpired:
        code, status = 2, 'timeout'
    except OSError:
        code, status = 2, 'launch_error'
    report = dict(schema_version=1, status=status, exit_code=code,
                  duration_seconds=round(time.monotonic()-start, 3))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report)+'\n', encoding='utf-8')
    return 0 if code == 0 else 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    sys.exit(run(Path(__file__).resolve().parent, args.output))
