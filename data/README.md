# Run-record schema

Store one JSON object per line. Do not upload large checkpoints, videos or private robot logs; put a stable reference, checksum or access-controlled tracker URL in `evidence` instead.

```json
{
  "task": "balance_recovery",
  "condition": "nominal",
  "seed": 11,
  "source_commit": "abc1234",
  "command": "uv run evaluate ... --seed 11",
  "evidence": "artifacts/eval_seed_11.csv#sha256=...",
  "evaluated_episodes": 30,
  "success_rate": 0.73,
  "fall_rate": 0.20,
  "mean_episode_seconds": 8.4,
  "safety_events": 0,
  "latency_ms_p95": 3.1
}
```

The example is a schema illustration, not a measured result. Records must use values observed from the evaluation run.

