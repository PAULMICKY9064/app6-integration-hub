import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_example_flow_is_valid_json():
    flow = json.loads((ROOT / "flows" / "example-file-watcher.json").read_text())
    assert isinstance(flow, list)
    assert any(node.get("id") == "simple-process" for node in flow)


def test_nodered_port_binds_localhost_only():
    compose = (ROOT / "docker-compose.yml").read_text()
    assert "127.0.0.1:1880:1880" in compose
    assert '"1880:1880"' not in compose
