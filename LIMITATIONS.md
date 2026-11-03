# Limitations

- This tool does not train, replay or independently verify a policy; it validates supplied evidence and computes summaries.
- A valid schema is not proof that a simulation is physically accurate or that a policy transfers to hardware.
- Three seeds are a minimum protocol, not a guarantee of statistical significance for every effect size.
- `latency_ms_p95` may only be reported when measured with a documented timing method and hardware context.
- Hardware deployment requires a separate safety review, speed limits, an emergency-stop procedure and supervised incremental tests.
- Do not compare results generated with different task definitions, robot models, observation contracts or evaluation episode budgets without documenting the difference.

