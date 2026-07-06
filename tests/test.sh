#!/bin/bash
# Verifier entrypoint. Runs the pytest suite that asserts the actual
# produced values of /app/report.json, then writes both reward.txt and
# ctrf.json to /logs/verifier/. pytest and pytest-json-ctrf are baked
# into environment/Dockerfile, so nothing is installed here.

set -u

VERIFIER_DIR="/logs/verifier"
REWARD_FILE="${VERIFIER_DIR}/reward.txt"
CTRF_FILE="${VERIFIER_DIR}/ctrf.json"

mkdir -p "${VERIFIER_DIR}"

# Run pytest with the CTRF reporter so we get a structured results file.
# Exit code 0 = all tests passed, anything else = at least one failure.
pytest /tests/test_outputs.py \
    --ctrf="${CTRF_FILE}" \
    -rA
status=$?

if [ "${status}" -eq 0 ]; then
    echo 1 > "${REWARD_FILE}"
else
    echo 0 > "${REWARD_FILE}"
fi

exit "${status}"
