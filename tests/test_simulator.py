from pathlib import Path

from rewindstream.config import load_config
from rewindstream.policy import make_policy
from rewindstream.simulator import simulate
from rewindstream.trace import synthetic_trace

CONFIG = Path(__file__).parents[1] / "configs" / "m0.yaml"


def run(policy_name: str):
    config = load_config(CONFIG)
    chunks = synthetic_trace(config.simulation)
    return simulate(chunks, make_policy(policy_name, config.policy), config.simulation)


def test_policies_respect_budget() -> None:
    for name in ("live_only", "rewind_threshold"):
        result = run(name)
        assert result.transmitted_bytes <= result.budget_bytes


def test_rewind_improves_event_recall() -> None:
    live = run("live_only")
    rewind = run("rewind_threshold")
    assert rewind.event_recall > live.event_recall
    assert rewind.semantic_utility > live.semantic_utility


def test_run_is_deterministic() -> None:
    assert run("rewind_threshold") == run("rewind_threshold")
