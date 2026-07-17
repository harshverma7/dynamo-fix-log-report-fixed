# dynamo/log-report (fixed practice task)

Parse `/app/access.log` and write `/app/report.json` with `total_requests`, `unique_ips`, and `top_path`.

## Calibrate

```bash
harbor run -p . --agent oracle   # expect reward 1.0
harbor run -p . --agent nop      # expect reward 0.0
```

## Layout

- `instruction.md` — agent prompt
- `solution/` — oracle (`solve.sh` → `solve.py`)
- `environment/Dockerfile` — single agent+verifier image (digest-pinned)
- `tests/` — pytest verifier (overlaid only at verify time)
- `task.toml` — Harbor manifest
