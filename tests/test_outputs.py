"""Verifier for the log-report task.

Each test corresponds 1:1 to one numbered success criterion in
instruction.md. The docstring of each test names the criterion it
verifies.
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
    # If the file is missing or malformed, the fixture fails every
    # test that depends on it.
    raw = REPORT_PATH.read_text()
    return json.loads(raw)


def test_criterion_1_report_exists_and_is_json_object():
    """Criterion 1: /app/report.json exists and is a valid JSON object."""
    assert REPORT_PATH.exists(), "/app/report.json was not produced"
    parsed = json.loads(REPORT_PATH.read_text())
    assert isinstance(parsed, dict), "report must be a JSON object"


def test_criterion_2_report_has_exactly_the_required_keys(report):
    """Criterion 2: keys are exactly total_requests, unique_ips, top_path."""
    assert set(report.keys()) == REQUIRED_KEYS, (
        f"expected exactly {sorted(REQUIRED_KEYS)}, got {sorted(report.keys())}"
    )


def test_criterion_3_total_requests(report):
    """Criterion 3: total_requests equals the number of non-empty log lines."""
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, "
        f"got {report['total_requests']}"
    )


def test_criterion_4_unique_ips(report):
    """Criterion 4: unique_ips equals the count of distinct client IPs."""
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, "
        f"got {report['unique_ips']}"
    )


def test_criterion_5_top_path(report):
    """Criterion 5: top_path equals the most frequently requested path."""
    assert report["top_path"] == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, "
        f"got {report['top_path']!r}"
    )
