import json
import re
from collections import Counter
from pathlib import Path


def _expected_from_log():
    paths, ips, total = Counter(), set(), 0
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1

    max_count = max(paths.values())
    top_path = min(p for p, c in paths.items() if c == max_count)
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top_path,
    }


EXPECTED = _expected_from_log()
REPORT_PATH = Path("/app/report.json")


def test_report_written_to_app_report_json():
    """The agent must write the report to /app/report.json."""
    assert REPORT_PATH.exists(), "expected report at /app/report.json"


def test_report_is_valid_json_with_required_keys_only():
    """The report must be valid JSON with exactly the keys total_requests, unique_ips, and top_path."""
    data = json.loads(REPORT_PATH.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_matches_log():
    """total_requests must equal the number of non-empty lines in /app/access.log."""
    data = json.loads(REPORT_PATH.read_text())
    assert data["total_requests"] == EXPECTED["total_requests"]


def test_unique_ips_matches_log():
    """unique_ips must equal the count of distinct client IP addresses in /app/access.log."""
    data = json.loads(REPORT_PATH.read_text())
    assert data["unique_ips"] == EXPECTED["unique_ips"]


def test_top_path_matches_log():
    """top_path must be the most frequent request path, breaking ties lexicographically."""
    data = json.loads(REPORT_PATH.read_text())
    assert data["top_path"] == EXPECTED["top_path"]
