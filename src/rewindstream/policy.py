from __future__ import annotations

from abc import ABC, abstractmethod

from .config import PolicyConfig
from .model import Chunk


class Policy(ABC):
    name: str

    @abstractmethod
    def select(self, chunks: list[Chunk]) -> list[int]:
        """Return chunk indices in transmission-priority order."""


class LiveOnlyPolicy(Policy):
    name = "live_only"

    def __init__(self, config: PolicyConfig) -> None:
        self.config = config

    def select(self, chunks: list[Chunk]) -> list[int]:
        return [chunk.index for chunk in chunks if chunk.index % self.config.live_stride == 0]


class RewindThresholdPolicy(Policy):
    name = "rewind_threshold"

    def __init__(self, config: PolicyConfig) -> None:
        self.config = config

    def select(self, chunks: list[Chunk]) -> list[int]:
        selected: list[int] = []
        seen: set[int] = set()

        def add(index: int) -> None:
            if 0 <= index < len(chunks) and index not in seen:
                selected.append(index)
                seen.add(index)

        above_threshold = False
        for chunk in chunks:
            if chunk.index % self.config.live_stride == 0:
                add(chunk.index)
            triggered = chunk.semantic_score >= self.config.trigger_threshold
            if triggered and not above_threshold:
                for index in range(chunk.index - self.config.rewind_chunks, chunk.index + 1):
                    add(index)
            above_threshold = triggered
        return selected


def make_policy(name: str, config: PolicyConfig) -> Policy:
    policies = {
        LiveOnlyPolicy.name: LiveOnlyPolicy,
        RewindThresholdPolicy.name: RewindThresholdPolicy,
    }
    try:
        return policies[name](config)
    except KeyError as error:
        raise ValueError(f"unknown policy {name!r}; choose from {sorted(policies)}") from error
