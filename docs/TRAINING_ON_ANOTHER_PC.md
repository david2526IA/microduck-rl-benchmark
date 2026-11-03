# Training on another computer

## Rule of use

`git clone` downloads source code. It must not start GPU training by itself. On the training machine, first install and validate each project; start a long run only with the explicit training command shown below. Keep the terminal log, commit SHA, configuration and result files together.

## Portfolio training map

| Project | Status | Entry point |
|---|---|---|
| XLeRobot Digital Twin | Ready for PPO experiment protocol | [`xlerobot-digital-twin/docs/REMOTE_TRAINING.md`](https://github.com/david2526IA/xlerobot-digital-twin/blob/main/docs/REMOTE_TRAINING.md) |
| Microduck RL | Ready for smoke validation and long PPO jobs | Private `microduck_rl` repository; commands below |
| LeRobot SO-101 / LeKiwi | Ready after hardware, calibration and dataset audit | [`lerobot-lekiwi-docs`](https://github.com/david2526IA/lerobot-lekiwi-docs) |
| Vision-Guided Manipulation | Not a training project yet | Current MVP uses an explainable HSV baseline; do not claim learned-detector results |
| Microduck RL Benchmark | Evaluation only | This repository validates run evidence; it does not train policies |

## Microduck RL on the training PC

Requirements: Linux/WSL2 with a CUDA-capable NVIDIA GPU, `git`, `uv`, and access to the private repository. The full project uses MuJoCo Warp/PPO and can consume substantial VRAM; do not run more than one training process on an 8 GB GPU.

```bash
git clone https://github.com/david2526IA/microduck_rl.git
cd microduck_rl
uv sync
uv run --with pytest pytest tests/
```

Before a long run, use the documented small smoke check. It verifies configuration, NaN guards and task construction; it is not a benchmark result:

```bash
uv run train Mjlab-Velocity-Flat-MicroDuck \
  --env.scene.num-envs 64 \
  --agent.max_iterations 5
```

After the smoke check succeeds and no other GPU process is active, the repository's documented long-run entry point is:

```bash
./scripts/train_reachy_tug_resilient.sh 60000
```

This task uses the active reward/self-play configuration. Preserve its output directory, the exact Git commit and the experiment tracker reference. Do not run archived scripts or resume checkpoints created before the currently documented training regime.

## XLeRobot Digital Twin on the training PC

```bash
git clone https://github.com/david2526IA/xlerobot-digital-twin.git
cd xlerobot-digital-twin
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements-rl.txt
pip install -e .
python scripts/validate_twin.py
python scripts/smoke_env.py
python scripts/run_sim2real_protocol.py --condition nominal --output-dir outputs/sim2real
```

Run the randomized condition only after the nominal experiment finishes. Hardware execution remains disabled until calibration and safety gates are completed.

## LeRobot training gate

The LeRobot field guide has the setup and command details, but it requires a calibrated robot and an audited dataset. Do not train a policy until the dataset split, camera contract and evaluation episodes are documented. Hardware policy playback requires low-speed supervised checks first.

## Evidence handoff

When a run completes, create a JSONL record for this repository following [`data/README.md`](../data/README.md), then validate it:

```bash
microduck-benchmark validate --input path/to/measured_runs.jsonl
microduck-benchmark report --input path/to/measured_runs.jsonl --output artifacts/report.md
```

Only publish the generated report when its evidence references are retained and reviewable.
