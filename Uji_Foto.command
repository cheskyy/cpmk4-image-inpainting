#!/bin/bash
set -e
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  echo "Jalankan bash setup.sh di folder proyek untuk menyiapkan demo."
  exit 1
fi
exec .venv/bin/python uji_foto.py
