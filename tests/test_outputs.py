import json
from pathlib import Path

def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"

def test_report_contents():
    """The report file contains the correct analysis."""
    with open("/app/report.json") as f:
        data = json.load(f)
    
    assert data.get("total_requests") == 6, "incorrect total_requests"
    assert data.get("unique_ips") == 3, "incorrect unique_ips"
    assert data.get("top_path") == "/index.html", "incorrect top_path"
