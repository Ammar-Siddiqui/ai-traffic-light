# AI Traffic Light Prototype

This project is a prototype for an AI-powered traffic light controller that aims to reduce commute time, minimize unnecessary waiting, and save fuel by reducing stops.

## Goals

- Simulate a single intersection with competing traffic flows.
- Build a baseline traffic controller.
- Measure delay, queue length, and wait time.
- Improve the controller with adaptive AI logic.

## Project structure

- `src/` - prototype source code
- `tests/` - unit tests
- `docs/` - architecture and design notes
- `requirements.txt` - Python dependencies

## How to run

### Text simulation
```bash
cd ~/Projects/ai-traffic-light
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

### Visual simulation
```bash
python run_visual.py
```

Simulation starts immediately with default settings.
- Click "Add N-S Car" to add a car to the north-south queue
- Click "Add E-W Car" to add a car to the east-west queue
- Light changes based on queue lengths (with equal priorities)
- Cars move when their light is green or if in intersection
- Status shows current light and queue lengths

## Next steps

1. Start with the rule-based controller in `src/controller.py`.
2. Improve the simulation in `src/sensor_sim.py`.
3. Add a learned decision model later.
4. Track performance using average delay and queue length.
