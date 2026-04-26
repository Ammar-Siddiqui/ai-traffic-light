from .traffic_light import Direction, LightState, TrafficLight
from .sensor_sim import IntersectionSensors


class TrafficController:
    def __init__(
        self,
        ns_rate=1.5,
        ew_rate=1.5,
        initial_ns_queue=0,
        initial_ew_queue=0,
        ns_priority=1.0,
        ew_priority=1.0,
        ns_service_rate=2,
        ew_service_rate=1,
        pedestrian_rate=0.0,
        ns_bus_rate=0.0,
        ew_bus_rate=0.0,
        bus_priority=3.0,
        min_green_steps=3,
        yellow_steps=1,
        seed=None,
    ):
        self.light = TrafficLight()
        self.sensors = IntersectionSensors(
            ns_rate,
            ew_rate,
            pedestrian_rate,
            seed,
            ns_bus_rate,
            ew_bus_rate,
        )
        self.sensors.north_south_queue = initial_ns_queue
        self.sensors.east_west_queue = initial_ew_queue
        self.ns_priority = ns_priority
        self.ew_priority = ew_priority
        self.ns_service_rate = ns_service_rate
        self.ew_service_rate = ew_service_rate
        self.bus_priority = bus_priority
        self.min_green_steps = min_green_steps
        self.yellow_steps = yellow_steps
        self.pending_direction = None
        self.metrics = {
            "total_delay": 0,
            "vehicles_served": 0,
            "buses_served": 0,
            "average_delay": 0.0,
            "steps": 0,
            "average_queue_length": 0.0,
        }

    def demand_for(self, direction):
        if direction == Direction.NORTH_SOUTH:
            return self.ns_priority * (
                self.sensors.north_south_queue
                + self.sensors.north_south_buses * self.bus_priority
            )

        pedestrian_demand = self.bus_priority if self.sensors.pedestrian_waiting else 0
        return self.ew_priority * (
            self.sensors.east_west_queue
            + self.sensors.east_west_buses * self.bus_priority
            + pedestrian_demand
        )

    def decide_direction(self):
        if self.sensors.pedestrian_waiting:
            return Direction.EAST_WEST

        ns_weighted = self.demand_for(Direction.NORTH_SOUTH)
        ew_weighted = self.demand_for(Direction.EAST_WEST)
        if ns_weighted > ew_weighted:
            return Direction.NORTH_SOUTH
        if ew_weighted > ns_weighted:
            return Direction.EAST_WEST
        return self.light.active_direction

    def decide(self):
        if self.decide_direction() == Direction.NORTH_SOUTH:
            return LightState.GREEN
        return LightState.RED

    def update_metrics(self, served, buses_served):
        queued = (
            self.sensors.total_north_south_queue()
            + self.sensors.total_east_west_queue()
        )
        self.metrics["total_delay"] += queued
        self.metrics["vehicles_served"] += served
        self.metrics["buses_served"] += buses_served
        self.metrics["steps"] += 1
        self.metrics["average_queue_length"] = (
            self.metrics["total_delay"] / self.metrics["steps"]
        )
        if self.metrics["vehicles_served"] > 0:
            self.metrics["average_delay"] = (
                self.metrics["total_delay"] / self.metrics["vehicles_served"]
            )

    def _start_yellow_if_needed(self):
        desired_direction = self.decide_direction()
        if (
            desired_direction != self.light.active_direction
            and self.light.timer >= self.min_green_steps
        ):
            self.pending_direction = desired_direction
            self.light.set_yellow(self.light.active_direction)
            return True
        return False

    def _finish_yellow_if_ready(self):
        if self.light.is_yellow() and self.light.timer >= self.yellow_steps:
            self.light.set_green(self.pending_direction)
            self.pending_direction = None
            return True
        return False

    def _serve_direction(self, direction):
        if direction == Direction.NORTH_SOUTH:
            capacity = self.ns_service_rate
            buses_served = min(capacity, self.sensors.north_south_buses)
            self.sensors.north_south_buses -= buses_served
            capacity -= buses_served
            cars_served = min(capacity, self.sensors.north_south_queue)
            self.sensors.north_south_queue -= cars_served
            return cars_served + buses_served, buses_served

        capacity = self.ew_service_rate
        buses_served = min(capacity, self.sensors.east_west_buses)
        self.sensors.east_west_buses -= buses_served
        capacity -= buses_served
        cars_served = min(capacity, self.sensors.east_west_queue)
        self.sensors.east_west_queue -= cars_served
        self.sensors.pedestrian_waiting = False
        return cars_served + buses_served, buses_served

    def step(self):
        ns_arrivals, ew_arrivals = self.sensors.simulate_step()

        served = 0
        buses_served = 0
        if self.light.is_yellow():
            self._finish_yellow_if_ready()
        elif not self._start_yellow_if_needed():
            served, buses_served = self._serve_direction(self.light.active_direction)

        self.update_metrics(served, buses_served)
        self.light.tick()
        return ns_arrivals, ew_arrivals

    def status(self):
        return (
            f"Light={self.light}, {self.sensors}, "
            f"avg_delay={self.metrics['average_delay']:.2f}, "
            f"avg_queue={self.metrics['average_queue_length']:.2f}, "
            f"served={self.metrics['vehicles_served']}, "
            f"buses_served={self.metrics['buses_served']}"
        )
