import json
from pathlib import Path


def test_example_flow_is_valid_json():
    flow_path = Path(__file__).resolve().parents[1] / "flows" / "example-file-watcher.json"
    nodes = json.loads(flow_path.read_text(encoding="utf-8"))
    assert isinstance(nodes, list)
    assert any(node.get("id") == "simple-process" for node in nodes)


def test_nodered_port_is_localhost_only():
    compose = (Path(__file__).resolve().parents[1] / "docker-compose.yml").read_text(encoding="utf-8")
    assert "127.0.0.1:1880:1880" in compose
    assert '"1880:1880"' not in compose
