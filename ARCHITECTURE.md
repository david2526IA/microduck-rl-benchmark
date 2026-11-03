# Architecture

```text
RL environment / experiment tracker / evaluator
                   │
                   ▼
        one JSONL record per evaluation
                   │
                   ▼
      schema + protocol validation CLI
          │                    │
          ▼                    ▼
  missing evidence report   grouped statistics
          │                    │
          └──────────► Markdown benchmark report
```

The benchmark consumes records instead of importing an environment. This keeps task code, private checkpoints and robot interfaces separate from evaluation governance. A future adapter may export records from mjlab, W&B or CSV logs, but it must preserve the same evidence contract.

