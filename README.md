# A2A Protocol – Minimal POC (pip-based)

## Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

## Run Worker Agent
uvicorn agents.worker.main:app --port 8001

## Run Planner Agent
python agents/planner/main.py

## What This Demonstrates
- Agent-to-Agent protocol
- Task-based delegation
- Schema-first design
- Clean separation of agents