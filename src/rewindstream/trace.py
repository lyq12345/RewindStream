from __future__ import annotations

import random

from .config import SimulationConfig
from .model import Chunk


def synthetic_trace(config: SimulationConfig) -> list[Chunk]:
    rng = random.Random(config.seed)
    chunks: list[Chunk] = []
    count = config.duration_s // config.chunk_duration_s
    for index in range(count):
        timestamp = index * config.chunk_duration_s
        matches = [
            event_id
            for event_id, event_time in enumerate(config.event_times_s)
            if abs(timestamp - event_time) <= config.event_radius_s
        ]
        event_id = matches[0] if matches else None
        if event_id is None:
            score = rng.uniform(0.02, 0.25)
        else:
            distance = abs(timestamp - config.event_times_s[event_id])
            score = max(0.55, 1.0 - 0.16 * distance)
        chunks.append(Chunk(index, timestamp, config.chunk_bytes, round(score, 4), event_id))
    return chunks
