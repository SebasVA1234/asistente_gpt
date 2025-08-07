#!/usr/bin/env bash
set -e

# Carga variables de .env
export $(grep -v '^#' .env | xargs)

# Arranca FastAPI con Uvicorn
poetry run uvicorn main:app --host 0.0.0.0 --port 10000 --reload
