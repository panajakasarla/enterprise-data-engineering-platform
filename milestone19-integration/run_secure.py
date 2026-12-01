"""Run publication with bounded runtime and allowlisted operational output."""
import json
import subprocess
import sys
import time
import uuid
from pathlib import Path


def execute(args, timeout=300):
    start = time.monotonic()
    try:
        result = subprocess.run([sys.executable, str(Path(__file__).with_name('publish_cli.py')), *args], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout)
        code = result.returncode if result.returncode in (0, 1, 2) else 2
    except (OSError, subprocess.TimeoutExpired):
        code = 2
    return dict(run_id=str(uuid.uuid4()), event='csv_publication', exit_code=code, status={0:'published', 1:'rejected', 2:'error'}[code], duration_ms=round((time.monotonic()-start)*1000))


def main(argv=None):
    event = execute(sys.argv[1:] if argv is None else argv)
    print(json.dumps(event))
    return event['exit_code']


if __name__ == '__main__':
    raise SystemExit(main())
