# Approved base image, pinned by manifest-list digest for reproducibility.
# python:3.13-slim-bookworm digest (Docker Hub).
FROM python@sha256:fcbd8dfc2605ba7c2eca646846c5e892b2931e41f6227985154a596f26ab8ed7

# Verifier-only dependencies. Pinned so the build is deterministic and
# test.sh does not need network access at verify time.
RUN pip install --no-cache-dir \
    pytest==8.4.1 \
    pytest-json-ctrf==0.3.5

WORKDIR /app

# Agent-visible input only. No solution, no hint, no reference code
# is copied into the agent image.
COPY access.log /app/access.log
