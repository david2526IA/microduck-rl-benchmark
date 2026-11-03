from __future__ import annotations

import json
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml


def load_protocol(path: str | Path) -> dict[str, Any]:
    with Path(path).open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def load_records(path: str | Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for line_number, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON on line {line_number}: {exc.msg}") from exc
    return records


def validate_records(records: list[dict[str, Any]], protocol: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    required = set(protocol["required_fields"])
    tasks = set(protocol["tasks"])
    conditions = set(protocol["conditions"])
    expected_seeds = set(protocol["evaluation"]["seeds"])
    seen: set[tuple[str, str, int]] = set()
    for index, record in enumerate(records, start=1):
        missing = sorted(required - record.keys())
        if missing:
            errors.append(f"record {index}: missing {', '.join(missing)}")
            continue
        if record["task"] not in tasks:
            errors.append(f"record {index}: unknown task '{record['task']}'")
        if record["condition"] not in conditions:
            errors.append(f"record {index}: unknown condition '{record['condition']}'")
        if record["seed"] not in expected_seeds:
            errors.append(f"record {index}: seed {record['seed']} is outside the protocol")
        key = (record["task"], record["condition"], record["seed"])
        if key in seen:
            errors.append(f"record {index}: duplicate task/condition/seed {key}")
        seen.add(key)
        for metric in ("success_rate", "fall_rate"):
            if not isinstance(record[metric], (int, float)) or not 0 <= record[metric] <= 1:
                errors.append(f"record {index}: {metric} must be between 0 and 1")
        if not record["source_commit"] or not record["command"] or not record["evidence"]:
            errors.append(f"record {index}: source_commit, command and evidence must be non-empty")
        if not isinstance(record["evaluated_episodes"], int) or record["evaluated_episodes"] <= 0:
            errors.append(f"record {index}: evaluated_episodes must be a positive integer")
    return errors


def coverage(records: list[dict[str, Any]], protocol: dict[str, Any]) -> list[str]:
    present = {(r["task"], r["condition"], r["seed"]) for r in records}
    missing: list[str] = []
    for task in protocol["tasks"]:
        for condition in protocol["conditions"]:
            absent = sorted(set(protocol["evaluation"]["seeds"]) - {seed for t, c, seed in present if t == task and c == condition})
            if absent:
                missing.append(f"{task}/{condition}: missing seeds {absent}")
    return missing


def render_report(records: list[dict[str, Any]], protocol: dict[str, Any]) -> str:
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        grouped[(record["task"], record["condition"])].append(record)
    lines = ["# Microduck RL benchmark report", "", "Simulation-only status unless an individual record documents otherwise.", "", "| Task | Condition | n seeds | Success mean ± sd | Fall mean ± sd |", "|---|---:|---:|---:|---:|"]
    for (task, condition), group in sorted(grouped.items()):
        success = [float(row["success_rate"]) for row in group]
        falls = [float(row["fall_rate"]) for row in group]
        sd_success = statistics.stdev(success) if len(success) > 1 else 0.0
        sd_fall = statistics.stdev(falls) if len(falls) > 1 else 0.0
        lines.append(f"| {task} | {condition} | {len(group)} | {statistics.mean(success):.3f} ± {sd_success:.3f} | {statistics.mean(falls):.3f} ± {sd_fall:.3f} |")
    gaps = coverage(records, protocol)
    if gaps:
        lines.extend(["", "## Incomplete protocol coverage", ""] + [f"- {gap}" for gap in gaps])
    return "\n".join(lines) + "\n"

