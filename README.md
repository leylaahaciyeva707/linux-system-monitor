# 🐧 Linux System Monitor

<div align="center">

**A read-only Linux CLI for monitoring CPU, memory, and filesystem usage.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Linux-FCC624?logo=linux&logoColor=black)](#)
[![CI](https://github.com/leylaahaciyeva707/linux-system-monitor/actions/workflows/tests.yml/badge.svg)](https://github.com/leylaahaciyeva707/linux-system-monitor/actions/workflows/tests.yml)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

</div>

---

## Overview

Linux System Monitor is a lightweight command-line utility that reads CPU counters from `/proc/stat`, memory information from `/proc/meminfo`, and filesystem capacity through Python's `shutil.disk_usage`. It provides a quick local snapshot for Linux administration and system-monitoring practice.

## Features

- CPU utilization calculated from two readings of Linux CPU counters
- Memory usage based on `MemTotal` and `MemAvailable` (with a fallback to `MemFree`)
- Filesystem total, used, and free space for a selected path
- Human-readable terminal output
- Optional JSON export
- Installable package with a command-line entry point
- No third-party runtime dependencies

## Requirements

- Linux (the metrics depend on the Linux `/proc` filesystem)
- Python 3.10 or later

## Installation

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/leylaahaciyeva707/linux-system-monitor.git
cd linux-system-monitor
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

The `[dev]` extra installs pytest for running the test suite. The application itself uses only the Python standard library.

## Usage

Show available options:

```bash
python -m linux_monitor --help
```

Collect metrics for the root filesystem:

```bash
python -m linux_monitor --path /
```

Use a longer CPU sampling interval and export JSON:

```bash
python -m linux_monitor --interval 1 --path / --json metrics.json
```

The installed command is also available:

```bash
linux-system-monitor --interval 1 --path /
```

The CPU interval must be greater than 0 and no more than 10 seconds.

## Example output

```text
CPU utilization: 7.42%
Memory used: 38.16%
Disk used (/): 61.08%
```

Values above are illustrative; actual readings depend on the machine and sampling moment.

## JSON output

The `--json` option writes a structured snapshot containing:

- `cpu_percent`
- `memory.total_bytes`, `memory.available_bytes`, and `memory.used_percent`
- `disk.path`, `disk.total_bytes`, `disk.used_bytes`, `disk.free_bytes`, and `disk.used_percent`

## Tests

Install the development dependency and run:

```bash
python -m pytest -q
```

GitHub Actions tests the package on Python 3.10, 3.11, 3.12, and 3.13. Check the [workflow results](https://github.com/leylaahaciyeva707/linux-system-monitor/actions).

## Project structure

```text
linux-system-monitor/
├── .github/workflows/tests.yml
├── linux_monitor/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   └── metrics.py
├── tests/
│   └── test_metrics.py
├── pyproject.toml
├── LICENSE
└── README.md
```

## Scope and limitations

- Requires Linux kernel metrics exposed through `/proc`; it is not a cross-platform system monitor.
- CPU utilization is sampled over a short interval, so it represents a point-in-time estimate.
- It does not monitor remote hosts, persist historical metrics, or send alerts.
- It reads system metrics only and does not change system configuration.

## Responsible use

Use the tool on systems you own or are authorized to administer. Review exported metrics before sharing them if they may reveal information about your environment.

## Skills demonstrated

`Python` · `Linux` · `/proc` · `System Monitoring` · `CLI Design` · `JSON` · `pytest` · `GitHub Actions`

## Author

**Leyla Hacıyeva** — Computer Science student interested in cybersecurity, Linux, networking, and Blue Team operations.
