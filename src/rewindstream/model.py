from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    index: int
    timestamp_s: int
    size_bytes: int
    semantic_score: float
    event_id: int | None


@dataclass(frozen=True)
class Result:
    policy: str
    chunks_total: int
    chunks_sent: int
    transmitted_bytes: int
    budget_bytes: int
    budget_utilization: float
    event_recall: float
    semantic_utility: float

    def as_dict(self) -> dict[str, int | float | str]:
        return self.__dict__.copy()
