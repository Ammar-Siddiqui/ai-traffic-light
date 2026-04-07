from .traffic_light import LightState, TrafficLight
from .sensor_sim import IntersectionSensors


class TrafficController:
    def __init__(self, ns_rate=1.5, ew_rate=1.5, initial_ns_queue=0, initial_ew_queue=0, ns_priority=1.0, ew_priority=1.0):
        self.light = TrafficLight()
        self.sensors = IntersectionSensors(ns_rate, ew_rate)
        self.sensors.north_south_queue = initial_ns_queue
        self.sensors.east_west_queue = initial_ew_queue
        self.ns_priority = ns_priority
        self.ew_priority = ew_priority
        self.metrics = {
            "total_delay": 0,
            "vehicles_served": 0,
            "average_delay": 0.0,
        }

    def decide(self):
        ns_weighted = self.sensors.north_south_queue * self.ns_priority
        ew_weighted = self.sensors.east_west_queue * self.ew_priority
        if ns_weighted >= ew_weighted:
            return LightState.GREEN
        return LightState.RED

    def update_metrics(self):
        queued = self.sensors.north_south_queue + self.sensors.east_west_queue
        self.metrics["total_delay"] += queued
        self.metrics["vehicles_served"] += max(1, queued)
        self.metrics["average_delay"] = (
            self.metrics["total_delay"] / self.metrics["vehicles_served"]
        )

    def step(self):
        ns_arrivals, ew_arrivals = self.sensors.simulate_step()
        next_state = self.decide()
        self.light.set_state(next_state)
        self.update_metrics()
        if self.light.state == LightState.GREEN:
            self.sensors.north_south_queue = max(0, self.sensors.north_south_queue - 2)
        else:
            self.sensors.east_west_queue = max(0, self.sensors.east_west_queue - 1)
        self.light.tick()
        return ns_arrivals, ew_arrivals

    def status(self):
        return (
            f"Light={self.light}, {self.sensors}, "
            f"avg_delay={self.metrics['average_delay']:.2f}"
        )
