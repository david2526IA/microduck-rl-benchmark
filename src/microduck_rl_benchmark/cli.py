from __future__ import annotations

import argparse
from pathlib import Path

from .protocol import load_protocol, load_records, render_report, validate_records


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and report Microduck RL benchmark records")
    parser.add_argument("command", choices=("validate", "report"))
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--protocol", default="configs/benchmark_protocol.yaml", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    protocol = load_protocol(args.protocol)
    records = load_records(args.input)
    errors = validate_records(records, protocol)
    if errors:
        print("Validation failed:")
        print("\n".join(f"- {error}" for error in errors))
        return 2
    if args.command == "validate":
        print(f"Validated {len(records)} evidence-backed run records.")
        return 0
    if args.output is None:
        parser.error("report requires --output")
    report = render_report(records, protocol)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

