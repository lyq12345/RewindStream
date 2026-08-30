from __future__ import annotations

from .config import SimulationConfig
from .model import Chunk, Result
from .policy import Policy


def simulate(chunks: list[Chunk], policy: Policy, config: SimulationConfig) -> Result:
    by_index = {chunk.index: chunk for chunk in chunks}
    sent: list[Chunk] = []
    used = 0
    for index in policy.select(chunks):
        chunk = by_index[index]
        if used + chunk.size_bytes <= config.bandwidth_budget_bytes:
            sent.append(chunk)
            used += chunk.size_bytes

    all_events = {chunk.event_id for chunk in chunks if chunk.event_id is not None}
    sent_events = {chunk.event_id for chunk in sent if chunk.event_id is not None}
    event_recall = len(sent_events) / len(all_events) if all_events else 1.0
    possible_utility = sum(chunk.semantic_score for chunk in chunks)
    semantic_utility = sum(chunk.semantic_score for chunk in sent) / possible_utility
    return Result(
        policy=policy.name,
        chunks_total=len(chunks),
        chunks_sent=len(sent),
        transmitted_bytes=used,
        budget_bytes=config.bandwidth_budget_bytes,
        budget_utilization=round(used / config.bandwidth_budget_bytes, 4),
        event_recall=round(event_recall, 4),
        semantic_utility=round(semantic_utility, 4),
    )
