from .traffic_light import LightState, TrafficLight
from .sensor_sim import IntersectionSensors


class TrafficController:
    def __init__(self):
        self.light = TrafficLight()
        self.sensors = IntersectionSensors()
        self.metrics = {
            "total_delay": 0,
            "vehicles_served": 0,
            "average_delay": 0.0,
        }

    def decide(self):
        if self.sensors.pedestrian_waiting:
            return LightState.RED
        if self.sensors.north_south_queue >= self.sensors.east_west_queue:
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
        self.sensors.simulate_step()
        next_state = self.decide()
        self.light.set_state(next_state)
        self.update_metrics()
        if self.light.state == LightState.GREEN:
            self.sensors.north_south_queue = max(0, self.sensors.north_south_queue - 2)
        else:
            self.sensors.east_west_queue = max(0, self.sensors.east_west_queue - 1)
        if self.light.state == LightState.RED:
            self.sensors.reset_pedestrian()
        self.light.tick()

    def status(self):
        return (
            f"Light={self.light}, {self.sensors}, "
            f"avg_delay={self.metrics['average_delay']:.2f}"
        )
