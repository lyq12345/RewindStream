from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class SimulationConfig:
    duration_s: int
    chunk_duration_s: int
    chunk_bytes: int
    bandwidth_budget_bytes: int
    seed: int
    event_times_s: tuple[int, ...]
    event_radius_s: int


@dataclass(frozen=True)
class PolicyConfig:
    trigger_threshold: float
    rewind_chunks: int
    live_stride: int


@dataclass(frozen=True)
class Config:
    simulation: SimulationConfig
    policy: PolicyConfig


def load_config(path: str | Path) -> Config:
    raw: dict[str, Any] = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    sim = raw["simulation"]
    policy = raw["policy"]
    config = Config(
        simulation=SimulationConfig(
            duration_s=int(sim["duration_s"]),
            chunk_duration_s=int(sim["chunk_duration_s"]),
            chunk_bytes=int(sim["chunk_bytes"]),
            bandwidth_budget_bytes=int(sim["bandwidth_budget_bytes"]),
            seed=int(sim["seed"]),
            event_times_s=tuple(int(t) for t in sim["event_times_s"]),
            event_radius_s=int(sim["event_radius_s"]),
        ),
        policy=PolicyConfig(
            trigger_threshold=float(policy["trigger_threshold"]),
            rewind_chunks=int(policy["rewind_chunks"]),
            live_stride=int(policy["live_stride"]),
        ),
    )
    _validate(config)
    return config


def _validate(config: Config) -> None:
    sim, policy = config.simulation, config.policy
    positive = (sim.duration_s, sim.chunk_duration_s, sim.chunk_bytes, sim.bandwidth_budget_bytes)
    if any(value <= 0 for value in positive):
        raise ValueError("duration, chunk size, and budget must be positive")
    if sim.duration_s % sim.chunk_duration_s:
        raise ValueError("duration_s must be divisible by chunk_duration_s")
    if not 0.0 <= policy.trigger_threshold <= 1.0:
        raise ValueError("trigger_threshold must be in [0, 1]")
    if policy.rewind_chunks < 0 or policy.live_stride <= 0:
        raise ValueError("rewind_chunks must be non-negative and live_stride positive")
