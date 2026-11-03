from pathlib import Path

from microduck_rl_benchmark.protocol import coverage, load_protocol, render_report, validate_records


def protocol() -> dict:
    return load_protocol(Path("configs/benchmark_protocol.yaml"))


def record(seed: int, task: str = "balance_recovery", condition: str = "nominal") -> dict:
    return {
        "task": task,
        "condition": condition,
        "seed": seed,
        "source_commit": "abc1234",
        "command": "uv run evaluate --seed " + str(seed),
        "evidence": "local/eval.csv#sha256=example",
        "evaluated_episodes": 30,
        "success_rate": 0.5,
        "fall_rate": 0.3,
    }


def test_valid_protocol_records_pass() -> None:
    records = [record(seed) for seed in (11, 22, 33)]
    assert validate_records(records, protocol()) == []


def test_invalid_metrics_and_duplicate_fail() -> None:
    records = [record(11), record(11)]
    records[0]["success_rate"] = 1.2
    errors = validate_records(records, protocol())
    assert any("success_rate" in error for error in errors)
    assert any("duplicate" in error for error in errors)


def test_report_declares_incomplete_coverage() -> None:
    output = render_report([record(11)], protocol())
    assert "balance_recovery" in output
    assert "Incomplete protocol coverage" in output
    assert coverage([record(11)], protocol())

