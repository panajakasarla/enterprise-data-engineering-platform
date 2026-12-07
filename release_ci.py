"""CI entry point: test the release checker before executing its gates."""
import subprocess
import sys
from pathlib import Path


def run(root, runner=subprocess.run):
    for args in (('-m', 'unittest', 'test_release_check', 'test_release_ci', '-v'), ('release_check.py',)):
        try:
            result = runner([sys.executable, *args], cwd=root, timeout=600)
        except (OSError, subprocess.TimeoutExpired):
            return 2
        if result.returncode:
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(run(Path(__file__).resolve().parent))
