# AI Traffic Light Prototype

This project is a prototype for an AI-powered traffic light controller that aims to reduce commute time, minimize unnecessary waiting, and save fuel by reducing stops.

## Goals

- Simulate a single intersection with competing traffic flows.
- Build a baseline traffic controller.
- Measure delay, queue length, and throughput.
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
- Click "Add N-S Bus" or "Add E-W Bus" to add public transit demand
- Light changes based on weighted cars, buses, and pedestrian requests
- Cars and buses move when their direction is green or if already in the intersection
- Status shows current light and queue lengths

## Current controller behavior

- Each direction has its own `RED`, `YELLOW`, and `GREEN` state.
- A direction goes through `YELLOW` before the other side receives `GREEN`.
- Vehicles only enter the intersection on `GREEN`; `YELLOW` is treated as the transition/clearance phase.
- Queue sizes can be weighted with `ns_priority` and `ew_priority`.
- Buses receive extra demand weight through `bus_priority`, so public transit can pull the next green sooner.
- Buses are served before cars when their direction is green.
- Service rates are configurable with `ns_service_rate` and `ew_service_rate`.
- Metrics track total delay, vehicles actually served, average delay, and average queue length.
- A `seed` can be passed to `TrafficController` for reproducible simulations.

## Next steps

1. Start with the rule-based controller in `src/controller.py`.
2. Improve the simulation in `src/sensor_sim.py`.
3. Add a learned decision model later.
4. Track performance using average delay and queue length.
