#!/bin/sh

set -euo pipefail


.venv/bin/alembic -c migrations/initial-alembic.ini upgrade head
uv run fastapi dev --host 0.0.0.0