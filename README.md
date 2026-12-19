# micro-log-tailer

> Lightweight Python CLI utility (d891c6) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/gemma-gibson/micro-log-tailer.git
cd micro-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "beacon| delta| charlie"
log-tailer --verbose
```

## Highlights

- Build `0.6.6` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 gemma-gibson.
