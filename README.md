# Microduck RL Research Benchmark

> Evidence-first evaluation for reinforcement-learning experiments in MuJoCo.

[![CI](https://github.com/david2526IA/microduck-rl-benchmark/actions/workflows/ci.yml/badge.svg)](https://github.com/david2526IA/microduck-rl-benchmark/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Protocol](https://img.shields.io/badge/protocol-3%20seeds-0F766E)](configs/benchmark_protocol.yaml)
[![Evidence](https://img.shields.io/badge/results-evidence--first-F59E0B)](results/README.md)

This repository is an **original, framework-agnostic benchmark layer** for evaluating Microduck RL experiments. It records a fixed protocol, validates run evidence and turns measured runs into comparable tables. It does not contain robot-control code, model weights or claimed training results.

## En español

Es la infraestructura de evaluación del proyecto de investigación Microduck: fija tareas, semillas, condiciones, métricas y evidencias para que los resultados sean comparables. No entrena políticas, no mueve hardware y no incluye datos inventados. Los resultados solo se publican cuando exista un fichero de evidencia reproducible.

## Research question

For two simulated tasks - **balance/recovery** and **tug of war** - how do nominal and randomized training conditions affect success, robustness, episode length and safety events under a fixed multi-seed protocol?

## What is measured

| Metric | Meaning |
|---|---|
| `success_rate` | Successful episodes / evaluated episodes |
| `fall_rate` | Episodes ending in a fall / evaluated episodes |
| `mean_episode_seconds` | Average duration of evaluated episodes |
| `safety_events` | Count of declared safety-guard or invalid-state events |
| `latency_ms_p95` | 95th-percentile inference/control latency, if measured |

The canonical protocol uses 3 fixed seeds per task/condition. It only accepts results with a source commit, a reproducible command and an evidence reference such as a local CSV, a video checksum or an experiment-tracker URL.

## Quick start

```bash
git clone https://github.com/david2526IA/microduck-rl-benchmark.git
cd microduck-rl-benchmark
python -m venv .venv
```

Activate the environment and install it:

```bash
pip install -e ".[dev]"
microduck-benchmark validate --input path/to/measured_runs.jsonl
microduck-benchmark report --input path/to/measured_runs.jsonl --output artifacts/report.md
pytest
```

Each input line is one measured evaluation run. See [`data/README.md`](data/README.md) for the schema and [`results/README.md`](results/README.md) for the evidence policy.

## Scope and attribution

The experiments are intended to interoperate with the user's private Microduck environment and with the open-source projects [Microduck](https://github.com/pollen-robotics/microduck), [mjlab](https://github.com/mujocolab/mjlab) and MuJoCo. Their code, assets and licences remain separate; this repository neither republishes them nor claims their work as original.

Current status: protocol and validation tooling are implemented and CI-tested. No benchmark result is claimed until real runs are logged with the required evidence.

Read [`SPEC.md`](SPEC.md), [`ARCHITECTURE.md`](ARCHITECTURE.md), [`LIMITATIONS.md`](LIMITATIONS.md) and the [phase-0 audit](docs/PHASE_0_AUDIT.md) before producing or interpreting metrics.

## Training on another computer

Use the [remote-training handoff](docs/TRAINING_ON_ANOTHER_PC.md) as the entry point for the projects in this portfolio that actually train policies or models. It distinguishes ready-to-run training code from future training work, and never starts a long job merely because a repository was cloned.

## License

MIT © 2026 David. See [LICENSE](LICENSE).

**Autor** [David (@david2526IA)](https://github.com/david2526IA)
