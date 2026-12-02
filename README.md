# Linux System Monitor

A lightweight Linux command-line monitor that reads kernel-provided metrics from `/proc` and disk usage from Python's standard library. It is designed for learning Linux administration and defensive operations.

## Features
- CPU utilization sampled from `/proc/stat`
- Memory totals and availability from `/proc/meminfo`
- Filesystem usage for a selected path
- Human-readable output and JSON export
- Graceful message on non-Linux systems
- No elevated privileges or external dependencies required

## Run
```bash
python -m venv .venv
source .venv/bin/activate
python -m linux_monitor --interval 1 --path /
python -m linux_monitor --json snapshot.json
```

## Notes
CPU utilization is calculated between two samples. On Linux, `/proc` is a virtual filesystem maintained by the kernel. Disk usage uses `shutil.disk_usage`.

## Tests
```bash
pip install -e ".[dev]"
pytest -q
```
