from pathlib import Path

from rewindstream.config import load_config

CONFIG = Path(__file__).parents[1] / "configs" / "m0.yaml"


def test_load_checked_in_config() -> None:
    config = load_config(CONFIG)
    assert config.simulation.event_times_s == (8, 20)
    assert config.policy.rewind_chunks == 2
