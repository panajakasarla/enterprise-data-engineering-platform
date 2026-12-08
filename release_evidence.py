"""Run release CI and emit a minimal machine-readable evidence record."""
import json
import subprocess
import sys
import time
from pathlib import Path


def collect(root, runner=subprocess.run):
    start = time.monotonic()
    try:
        result = runner([sys.executable, 'release_ci.py'], cwd=root, timeout=660)
        code = result.returncode
        status = 'passed' if code == 0 else 'failed'
    except subprocess.TimeoutExpired:
        code, status = 2, 'timeout'
    except OSError:
        code, status = 2, 'launch_error'
    return {'schema_version': 1, 'status': status, 'exit_code': code,
            'duration_seconds': round(time.monotonic() - start, 3)}


if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    evidence = collect(root)
    print(json.dumps(evidence), flush=True)
    sys.exit(0 if evidence['exit_code'] == 0 else 1)
