# File Integrity Monitor — Day 003

A defensive CLI tool that detects added, removed and modified files by comparing SHA-256 hashes against a trusted baseline.

## Requirements
Python 3.10+; no external dependencies.

## Usage
Create a disposable `demo` directory with sample files, then run:

```sh
python integrity.py init demo baseline.json
python integrity.py check demo baseline.json
python -m unittest discover -s tests -v
```

Exit codes: 0 = success/no changes, 1 = changes detected, 2 = error. Initialization refuses to overwrite an existing baseline. Store the baseline outside the monitored directory and protect it from unauthorized modification.

## Limitations
Point-in-time content checks only; no real-time monitoring, authentication, metadata tracking or malware detection. Symlinks are skipped; scan only trusted, stable directories. Renames appear as removal plus addition. Use synthetic data.
