import json
from pathlib import Path

from rewindstream.cli import main

CONFIG = Path(__file__).parents[1] / "configs" / "m0.yaml"


def test_cli_outputs_json(capsys) -> None:
    assert main(["simulate", "--config", str(CONFIG), "--policy", "live_only"]) == 0
    output = json.loads(capsys.readouterr().out)
    assert output["policy"] == "live_only"
