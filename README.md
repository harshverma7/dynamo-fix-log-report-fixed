# Fixed Dynamo practice task: log-report

Harbor-calibrated fix of the broken `log-report` practice task.

## Local calibration

```bash
cd log-report   # or this repo root if cloned as the task dir
harbor run -p . --agent oracle   # expect reward 1.0
harbor run -p . --agent nop      # expect reward 0.0
```

## Layout

- `instruction.md` — agent prompt
- `task.toml` — Harbor manifest
- `environment/Dockerfile` — digest-pinned Python image + pytest
- `environment/access.log` — seed input
- `solution/` — oracle
- `tests/` — verifier (reward → `/logs/verifier/reward.txt`)

**Removed:** `environment/solution_hint.py` (leaked reference solution).
