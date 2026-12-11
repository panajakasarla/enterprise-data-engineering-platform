"""Run release gates in order; stop on the first failure."""
import subprocess
import sys
from pathlib import Path

GATES = (
    ('-m', 'unittest', 'discover', '-s', 'milestone18-schema-contract/tests', '-v'),
    ('-m', 'unittest', 'discover', '-s', 'milestone19-integration', '-v'),
    ('milestone19-integration/demo.py',),
)


def check(root, runner=subprocess.run):
    for gate in GATES:
        try:
            result = runner([sys.executable, *gate], cwd=root, timeout=180)
        except (OSError, subprocess.TimeoutExpired):
            return 2
        if result.returncode != 0:
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(check(Path(__file__).resolve().parent))
