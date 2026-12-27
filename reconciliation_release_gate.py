"""Run the producer and validator sequentially, failing closed on either error."""
import argparse
import math
import subprocess
import sys
from pathlib import Path


def run(root=None, timeout=30):
    root = Path(root) if root is not None else Path(__file__).resolve().parent
    producer = subprocess.run([sys.executable, str(root / 'reconciliation_smoke.py')], capture_output=True, timeout=timeout)
    if producer.returncode:
        return 1
    validator = subprocess.run([sys.executable, str(root / 'reconciliation_evidence_gate.py')], input=producer.stdout, capture_output=True, timeout=timeout)
    return 0 if validator.returncode == 0 else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--timeout', type=float, default=30)
    args = parser.parse_args()
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error('timeout must be finite and positive')
    try:
        return run(timeout=args.timeout)
    except (OSError, subprocess.TimeoutExpired):
        print('release gate execution failed', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
