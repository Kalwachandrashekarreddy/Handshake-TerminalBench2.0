"""Verifier for the log-report task.

Each test corresponds 1:1 to one numbered success criterion in
instruction.md. Names are kept short and stable; the docstring of each
test names the criterion it verifies.

- test_criterion_1: /app/report.json exists and is a valid JSON object.
- test_criterion_2: object has exactly the three required keys and no others.
- test_criterion_3: total_requests matches the expected count.
- test_criterion_4: unique_ips matches the expected count.
- test_criterion_5: top_path matches the expected most-requested path.
"""
import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


@pytest.fixture(scope="module")
def report():
    # Criterion 1 (existence) is enforced by reading; if the file is
    # missing or malformed the fixture fails the test that loads it.
    raw = REPORT_PATH.read_text()
    return json.loads(raw)


# --- Criterion 1: file exists and is a valid JSON object. ---
def test_criterion_1_report_exists_and_is_json_object():
    """Criterion 1: /app/report.json exists and is a valid JSON object."""
    assert REPORT_PATH.exists(), "/app/report.json was not produced"
    parsed = json.loads(REPORT_PATH.read_text())
    assert isinstance(parsed, dict), "report must be a JSON object"


# --- Criterion 2: exactly the three required keys. ---
def test_criterion_2_report_has_exactly_the_required_keys(report):
    """Criterion 2: keys are exactly total_requests, unique_ips, top_path."""
    assert set(report.keys()) == REQUIRED_KEYS, (
        f"expected exactly {sorted(REQUIRED_KEYS)}, got {sorted(report.keys())}"
    )


# --- Criterion 3: total_requests equals 6. ---
def test_criterion_3_total_requests(report):
    """Criterion 3: total_requests equals the number of non-empty log lines."""
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, "
        f"got {report['total_requests']}"
    )


# --- Criterion 4: unique_ips equals 3. ---
def test_criterion_4_unique_ips(report):
    """Criterion 4: unique_ips equals the count of distinct client IPs."""
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, "
        f"got {report['unique_ips']}"
    )


# --- Criterion 5: top_path equals /index.html. ---
def test_criterion_5_top_path(report):
    """Criterion 5: top_path equals the most frequently requested path."""
    assert report["top_path"] == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, "
        f"got {report['top_path']!r}"
    )
