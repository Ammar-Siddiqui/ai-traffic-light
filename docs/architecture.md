# AI Traffic Light Architecture

## Overview

This prototype is divided into three main layers:

1. `src/sensor_sim.py`
   - Simulates traffic arrival and pedestrian requests.
   - Produces current queue sizes and wait flags.
   - Supports seeded randomness for reproducible experiments.

2. `src/controller.py`
   - Implements the traffic decision logic.
   - Uses sensor state to choose light states.
   - Updates performance metrics.
   - Tracks delay, queue length, and served-vehicle throughput.
   - Gives buses extra weight when scoring demand, then serves buses first.

3. `src/traffic_light.py`
   - Represents the two-direction light state machine.
   - Tracks independent red, yellow, and green states for north-south and east-west traffic.
   - Tracks current color and timer.

## Goals

- Keep the simulator and controller separate.
- Make the controller easy to replace with more advanced logic.
- Measure results in a reproducible way.

## Future improvements

- Add more realistic arrival rates per direction.
- Use a machine learning model to predict the best phase.
- Add reinforcement learning or supervised training.
- Track stop count, fuel proxy, and throughput.
- Add an explicit all-red pedestrian phase instead of routing pedestrian requests through the east-west phase.
