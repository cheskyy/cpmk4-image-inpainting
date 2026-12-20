#!/bin/bash
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
exec "$here/.venv/bin/python" -u "$here/benchmark.py" "$@"
