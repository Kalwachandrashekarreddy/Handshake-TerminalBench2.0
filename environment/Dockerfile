# Approved base image, pinned by manifest-list @sha256 digest for
# reproducibility. Update with scripts/get-base-digest.sh if the tag changes.
FROM python@sha256:fcbd8dfc2605ba7c2eca646846c5e892b2931e41f6227985154a596f26ab8ed7

# Verifier-only dependencies. Pinned so the build is deterministic and
# test.sh does not need network access at verify time.
RUN pip install --no-cache-dir \
    pytest==8.4.1 \
    pytest-json-ctrf==0.3.5

WORKDIR /app

# Agent-visible input only. Never COPY solution/, solve.sh, or any
# reference code into the agent image. That's a leaked answer.
COPY access.log /app/access.log
