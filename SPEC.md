# Specification

## Objective

Provide a reproducible, evidence-first protocol that compares RL policies across Microduck simulation tasks without modifying the robot runtime or fabricating experimental outcomes.

## MVP scope

- Tasks: `balance_recovery` and `tug_of_war`.
- Conditions: `nominal` and `domain_randomized`.
- Three fixed seeds per task/condition.
- JSONL run records, validation CLI and Markdown summary generation.
- Simulation evidence only until a separately documented hardware protocol is approved.

## Acceptance criteria

1. Every accepted record includes task, condition, seed, source commit, command and evidence reference.
2. The validator reports missing seeds and rejects invalid rates, missing evidence and unknown tasks.
3. The report identifies sample count and mean/standard deviation for every complete group.
4. No result is committed as a benchmark claim unless its source evidence is available and reviewable.

## Non-goals

Training policies, publishing model weights, remote jobs, physical deployment and comparisons to external claims are outside this repository's initial scope.

