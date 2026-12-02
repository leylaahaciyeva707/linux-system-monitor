import argparse
import json
from pathlib import Path

from .metrics import snapshot


def main(argv=None):
    parser = argparse.ArgumentParser(description="Read-only Linux system metrics monitor")
    parser.add_argument("--interval", type=float, default=0.25)
    parser.add_argument("--path", default="/")
    parser.add_argument("--json", dest="json_path")
    args = parser.parse_args(argv)
    try:
        data = snapshot(args.path, args.interval)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"CPU utilization: {data['cpu_percent']}%")
    print(f"Memory used: {data['memory']['used_percent']}%")
    print(f"Disk used ({data['disk']['path']}): {data['disk']['used_percent']}%")
    if args.json_path:
        Path(args.json_path).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return 0
