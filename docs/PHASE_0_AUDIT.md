# Phase 0 audit

Date: 2026-11-03

## Available foundation

The private `microduck_rl` repository is a Python/MuJoCo Warp and PPO environment with Apache-2.0 licensing. Its active `develop` branch exposes task configurations for balance, recovery, locomotion, ground pick, tug of war and other skills. It includes CPU-oriented configuration/regression tests, ONNX export tooling and video-recording utilities.

The latest reviewed changes focus on Microduck self-play tug-of-war behaviour. Existing guidance identifies a 64-environment, 5-iteration smoke test as a configuration check, and reserves large training jobs for a CUDA environment.

## Environment snapshot

- GPU detected: NVIDIA GeForce RTX 5070 Laptop GPU, 8 GB VRAM.
- Python available: 3.12 and 3.15; the proposed reproducible baseline targets Python 3.12.
- No active WSL or Windows training process was observed during the audit.
- The private repository documentation warns against concurrent GPU training and against touching live WSL logs/checkpoints.

## Risks and decisions

| Risk | Decision |
|---|---|
| Training could consume GPU or conflict with a live WSL job | No training is started by this benchmark. |
| Private code, logs or models may contain sensitive material | This public layer accepts references and summaries, not private artifacts. |
| Upstream task code is not original portfolio work | Preserve attribution; publish only original evaluation protocol and tooling here. |
| Simulated success may be misrepresented as hardware success | `simulation_only` is required in the MVP and evidence status must be stated. |
| Reward/task differences confound comparisons | Store commit, command, task and condition for every run. |

## Proposed next phase

Run a small, non-destructive smoke evaluation only after selecting a clean environment and confirming no live training. Then log three seeds for one task and condition before expanding to the full nominal-versus-randomized matrix. No metric will be committed until backed by run evidence.

