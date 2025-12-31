#!/bin/bash
set -e

# Start application
echo "Starting KisanDrishti (v2 Stack)..."
uvicorn app.main:app --host 0.0.0.0 --port 8000
