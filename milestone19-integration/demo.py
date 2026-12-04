"""Run a self-contained secure publication smoke test with synthetic data."""
import json
import tempfile
from pathlib import Path
from run_secure import execute


def demo():
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        source, target, contract = (root / name for name in ('input.csv', 'output.csv', 'contract.json'))
        contract.write_text('{"columns": ["id", "amount"]}', encoding='utf-8')
        valid = 'id,amount\n1,20\n'
        source.write_text(valid, encoding='utf-8')
        args = [str(source), str(target), str(contract), '--required', 'amount', '--key', 'id']
        first = execute(args, timeout=15)
        if first['exit_code'] != 0 or target.read_text(encoding='utf-8') != valid:
            raise RuntimeError('Publication smoke test failed')
        source.write_text(valid + '1,30\n', encoding='utf-8')
        second = execute(args, timeout=15)
        if second['exit_code'] != 1 or target.read_text(encoding='utf-8') != valid:
            raise RuntimeError('Rejection smoke test failed')
        return {'published': first, 'rejected': second, 'previous_output_preserved': True}


if __name__ == '__main__':
    print(json.dumps(demo()))
