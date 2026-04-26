import random


class IntersectionSensors:
    def __init__(
        self,
        ns_rate=1.5,
        ew_rate=1.5,
        pedestrian_rate=0.0,
        seed=None,
        ns_bus_rate=0.0,
        ew_bus_rate=0.0,
    ):
        self.north_south_queue = 0
        self.east_west_queue = 0
        self.north_south_buses = 0
        self.east_west_buses = 0
        self.ns_rate = ns_rate  # average cars per step for N-S
        self.ew_rate = ew_rate  # average cars per step for E-W
        self.ns_bus_rate = ns_bus_rate
        self.ew_bus_rate = ew_bus_rate
        self.pedestrian_rate = pedestrian_rate
        self.pedestrian_waiting = False
        self._rng = random.Random(seed)

    def simulate_step(self):
        # Use Poisson-like distribution for arrivals
        ns_arrivals = sum(1 for _ in range(3) if self._rng.random() < self.ns_rate / 3)
        ew_arrivals = sum(1 for _ in range(3) if self._rng.random() < self.ew_rate / 3)
        self.north_south_queue += ns_arrivals
        self.east_west_queue += ew_arrivals
        ns_bus_arrivals = 1 if self._rng.random() < self.ns_bus_rate else 0
        ew_bus_arrivals = 1 if self._rng.random() < self.ew_bus_rate else 0
        self.north_south_buses += ns_bus_arrivals
        self.east_west_buses += ew_bus_arrivals
        if self._rng.random() < self.pedestrian_rate:
            self.pedestrian_waiting = True
        return ns_arrivals, ew_arrivals

    def total_north_south_queue(self):
        return self.north_south_queue + self.north_south_buses

    def total_east_west_queue(self):
        return self.east_west_queue + self.east_west_buses

    def __str__(self) -> str:
        pedestrian_status = "waiting" if self.pedestrian_waiting else "clear"
        return (
            f"N-S cars={self.north_south_queue}, "
            f"N-S buses={self.north_south_buses}, "
            f"E-W cars={self.east_west_queue}, "
            f"E-W buses={self.east_west_buses}, "
            f"pedestrian={pedestrian_status}"
        )
