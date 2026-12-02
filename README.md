# Linux System Monitor

A lightweight, read-only Linux CLI for observing CPU, memory, and filesystem usage.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Platform](https://img.shields.io/badge/Platform-Linux-FCC624?logo=linux&logoColor=black) ![License](https://img.shields.io/badge/License-MIT-blue)

## Features
- CPU utilization sampled from `/proc/stat`
- Memory usage from `/proc/meminfo`
- Filesystem capacity and free-space reporting
- Human-readable output and JSON export
- Installable Python package and command-line entry point
- No third-party runtime dependencies

## Requirements
- Linux
- Python 3.10+

## Install
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

On Windows, activate with `.venv\\Scripts\\activate`; metric collection itself requires Linux.

## Run
```bash
python -m linux_monitor --help
linux-system-monitor --interval 0.5 --path /
linux-system-monitor --json metrics.json
```

## Tests
```bash
python -m pytest -q
```

## Implementation notes
CPU utilization is calculated from two readings of Linux CPU counters. Memory values are read from kernel-provided memory information; filesystem usage uses Python's `shutil.disk_usage`.

## Scope
This is a read-only monitoring utility. It does not modify system settings or collect data from remote hosts.

## License
MIT. See [LICENSE](LICENSE).
