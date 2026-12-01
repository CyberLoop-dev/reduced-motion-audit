import argparse
import json
import sys
from pathlib import Path
from .scanner import scan_paths


def main():
    parser = argparse.ArgumentParser(description="Find CSS motion declarations outside reduced-motion media blocks.")
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    missing = [str(path) for path in args.paths if not path.exists()]
    if missing:
        print("error: paths not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    try:
        findings = scan_paths(args.paths)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(findings, indent=2))
    else:
        for item in findings:
            print(f"{item['file']}:{item['line']}: {item['property']} outside a recognized reduced-motion block")
        print(f"{len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
