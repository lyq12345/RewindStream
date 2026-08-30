from __future__ import annotations

import argparse
import json
from collections.abc import Sequence

from .config import load_config
from .policy import make_policy
from .simulator import simulate
from .trace import synthetic_trace


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="rewindstream")
    subparsers = parser.add_subparsers(dest="command", required=True)
    run = subparsers.add_parser("simulate", help="run the Milestone 0 simulator")
    run.add_argument("--config", required=True)
    run.add_argument("--policy", choices=("live_only", "rewind_threshold"), required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    config = load_config(args.config)
    chunks = synthetic_trace(config.simulation)
    result = simulate(chunks, make_policy(args.policy, config.policy), config.simulation)
    print(json.dumps(result.as_dict(), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
