# Linux System Monitor

**A lightweight Linux CLI for observing CPU, memory, and filesystem usage.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Platform](https://img.shields.io/badge/Platform-Linux-FCC624?logo=linux&logoColor=black) ![License](https://img.shields.io/badge/License-MIT-blue)

## Overview
Collects basic host metrics using Linux kernel interfaces and Python's standard library. Intended for Linux administration practice and defensive-operations learning.

## Features
- CPU utilization sampled from /proc/stat
- Memory information from /proc/meminfo
- Filesystem capacity and free-space reporting
- Human-readable output and JSON export
- No third-party runtime dependencies

## Requirements
- Linux
- Python 3.10+

## Run
```bash
python cli.py --help
```

## Tests
```bash
python -m pip install pytest
python -m pytest -q
```

## Implementation notes
CPU utilization is derived from two readings of /proc/stat. Memory values come from /proc/meminfo; filesystem usage uses shutil.disk_usage.

## Scope
This is a read-only monitoring utility. It does not change system settings.

## License
MIT. See LICENSE.