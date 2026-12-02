<div align="center">

# 🐧 Linux System Monitor

**A lightweight, read-only command-line utility for monitoring Linux system resource usage.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Linux](https://img.shields.io/badge/Platform-Linux-FCC624?logo=linux&logoColor=black)](#)
[![CI](https://github.com/leylaahaciyeva707/linux-system-monitor/actions/workflows/tests.yml/badge.svg)](https://github.com/leylaahaciyeva707/linux-system-monitor/actions/workflows/tests.yml)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

</div>

---

## Overview

Linux System Monitor collects a concise snapshot of CPU utilization, memory usage, and filesystem capacity using Linux kernel information and Python's standard library.

It is designed as a small systems-programming project that demonstrates Linux fundamentals, resource monitoring, Python packaging, command-line design, and automated testing.

## Features

- **CPU utilization:** calculates usage from two readings of aggregate CPU counters in `/proc/stat`
- **Memory usage:** reads `MemTotal` and `MemAvailable` from `/proc/meminfo`
- **Filesystem usage:** reports total, used, and free space for a selected path
- **JSON export:** optionally writes the collected snapshot to a JSON file
- **CLI options:** configurable sampling interval and filesystem path
- **Installable package:** supports both `python -m` and an installed command
- **No runtime dependencies:** uses the Python standard library

## Requirements

- Linux operating system with `/proc` metrics available
- Python 3.10+
- `pytest` for development tests

The package can be installed on other platforms, but metric collection requires Linux.

## Installation

```bash
git clone https://github.com/leylaahaciyeva707/linux-system-monitor.git
cd linux-system-monitor

python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Usage

Show available options:

```bash
python -m linux_monitor --help
```

Collect a snapshot using the default root filesystem and sampling interval:

```bash
python -m linux_monitor
```

Choose a sampling interval and filesystem path:

```bash
python -m linux_monitor --interval 1 --path /home
```

Export the snapshot to JSON:

```bash
python -m linux_monitor --json metrics.json
```

After installation, the console command is also available:

```bash
linux-system-monitor --interval 0.5 --path /
```

## Example output

```text
CPU utilization: 12.34%
Memory used: 48.21%
Disk used (/): 37.8%
```

Values depend on the host at the time of sampling. The JSON report includes CPU percentage, memory totals/available bytes and percentage, and filesystem path/capacity values.

## How it works

1. Read aggregate CPU counters from `/proc/stat`.
2. Wait for the configured sampling interval and read the counters again.
3. Calculate CPU utilization from the difference between total and idle counters.
4. Read memory totals and available memory from `/proc/meminfo`.
5. Query filesystem capacity with `shutil.disk_usage`.
6. Print the snapshot and optionally serialize it as JSON.

## Tests

Run the test suite:

```bash
python -m pytest -q
```

GitHub Actions tests the package on Python 3.10, 3.11, 3.12, and 3.13. See the [latest workflow results](https://github.com/leylaahaciyeva707/linux-system-monitor/actions).

## Project structure

```text
linux-system-monitor/
├── .github/
│   └── workflows/
│       └── tests.yml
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

- Uses Linux `/proc` interfaces; it is not a cross-platform system monitor.
- CPU utilization is a point-in-time sample over the selected interval.
- Memory usage is derived from `MemTotal` and `MemAvailable`.
- Reports one selected filesystem path per run.
- Does not collect historical metrics, monitor remote hosts, or change system configuration.

## Responsible use

The tool is read-only and does not require elevated privileges for the metrics it collects. Review the output before sharing it, as system metrics and filesystem paths can reveal operational details.

## Skills demonstrated

`Python` · `Linux` · `/proc/stat` · `/proc/meminfo` · `System Monitoring` · `CLI Design` · `JSON` · `Packaging` · `pytest` · `GitHub Actions`

## Author

**Leyla Hacıyeva** — Computer Science student interested in cybersecurity, Linux, networking, and defensive operations.

- GitHub: [@leylaahaciyeva707](https://github.com/leylaahaciyeva707)

---

<div align="center">

*Understand the system. Monitor responsibly.*

</div>
