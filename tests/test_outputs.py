import json
from pathlib import Path

ARTIFACT_PATH = Path("/app/report.json")

def test_total_requests():
    """Verify criterion 1: The total number of request rows matches ground-truth."""
    assert ARTIFACT_PATH.exists(), "report.json file not found"
    data = json.loads(ARTIFACT_PATH.read_text())
    assert data.get("total_requests") == 6, f"Expected 6 total requests, got {data.get('total_requests')}"

def test_unique_ips():
    """Verify criterion 2: The total number of unique IP addresses matches ground-truth."""
    assert ARTIFACT_PATH.exists(), "report.json file not found"
    data = json.loads(ARTIFACT_PATH.read_text())
    assert data.get("unique_ips") == 3, f"Expected 3 unique IPs, got {data.get('unique_ips')}"

def test_top_path():
    """Verify criterion 3: The single most frequently requested path string matches ground-truth."""
    assert ARTIFACT_PATH.exists(), "report.json file not found"
    data = json.loads(ARTIFACT_PATH.read_text())
    assert data.get("top_path") == "/index.html", f"Expected top path to be '/index.html', got {data.get('top_path')}"