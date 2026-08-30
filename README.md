# RewindStream

RewindStream is a small research scaffold for **event-triggered semantic video streaming at the edge**. The core idea is to keep a low-cost rolling buffer, stream a lightweight live representation, and selectively "rewind" high-value context after an event is detected.

Milestone 0 intentionally uses a deterministic, trace-driven simulator. It gives us a runnable contract for policies, metrics, and experiments before integrating a real codec, detector, VLM, or network testbed.

## Milestone 0 question

Can an event-triggered rewind policy retain more task-relevant video context than live-only streaming under the same uplink budget?

## What is included

- A typed configuration loader with validation.
- A synthetic chunk trace with deterministic event scores.
- Two policies: `live_only` and `rewind_threshold`.
- A simulator reporting transmitted bytes, budget use, event recall, and semantic utility.
- A CLI, example YAML configuration, smoke tests, and one-command run script.

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
./scripts/run_m0.sh
pytest
```

Run either policy directly:

```bash
rewindstream simulate --config configs/m0.yaml --policy live_only
rewindstream simulate --config configs/m0.yaml --policy rewind_threshold
```

The command prints a JSON record suitable for experiment logs. With the checked-in config, the rewind policy should recover additional event context while respecting the same byte budget.

## Repository layout

```text
configs/                 Reproducible experiment configurations
scripts/                 Entry points for repeatable runs
src/rewindstream/        Library and CLI
tests/                   Unit and smoke tests
PLAN.md                  Milestones and experiment plan
```

## Current abstraction

Each video chunk has a byte size and semantic score. A policy observes chunks in timestamp order and chooses whether to send the current chunk or use available bandwidth to recover recent buffered context. The simulator enforces a global byte budget and evaluates event coverage and score-weighted utility.

This is not yet a claim about end-to-end video quality. It is the smallest executable harness for testing the system hypothesis and defining interfaces for later components.

## Reproducibility

- All randomness is controlled by `simulation.seed`.
- Configurations are checked into `configs/`.
- CLI output is machine-readable JSON.
- Milestone 0 has no GPU or dataset requirement.

## License

No license has been selected yet.
