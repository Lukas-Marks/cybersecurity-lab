import argparse
import hashlib
import json
from pathlib import Path


def snapshot(root):
    root = Path(root)
    if not root.is_dir():
        raise ValueError('Root must be a directory')
    result = {}
    for path in sorted(root.rglob('*')):
        if path.is_symlink() or not path.is_file():
            continue
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            for chunk in iter(lambda: stream.read(65536), b''):
                digest.update(chunk)
        result[path.relative_to(root).as_posix()] = digest.hexdigest()
    return result


def compare(before, after):
    return {
        'added': sorted(after.keys() - before.keys()),
        'removed': sorted(before.keys() - after.keys()),
        'modified': sorted(k for k in before.keys() & after.keys()
                           if before[k] != after[k]),
    }


def main():
    parser = argparse.ArgumentParser(description='Check file integrity')
    parser.add_argument('mode', choices=['init', 'check'])
    parser.add_argument('root', type=Path)
    parser.add_argument('baseline', type=Path)
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        baseline = args.baseline.resolve()
        if baseline.is_relative_to(root):
            raise ValueError('Keep baseline outside monitored directory')
        if args.mode == 'init':
            data = snapshot(root)
            with baseline.open('x', encoding='utf-8') as stream:
                json.dump(data, stream, indent=2)
            print(f'Saved {len(data)} hashes')
            return 0
        before = json.loads(baseline.read_text(encoding='utf-8'))
        if not isinstance(before, dict) or not all(
            isinstance(k, str) and isinstance(v, str) and len(v) == 64
            and all(c in '0123456789abcdef' for c in v)
            for k, v in before.items()
        ):
            raise ValueError('Invalid baseline')
        report = compare(before, snapshot(root))
        print(json.dumps(report, indent=2))
        return 1 if any(report.values()) else 0
    except (OSError, ValueError) as exc:
        parser.exit(2, f'Error: {exc}\n')


if __name__ == '__main__':
    raise SystemExit(main())
