import random


class IntersectionSensors:
    def __init__(self, ns_rate=1.5, ew_rate=1.5):
        self.north_south_queue = 0
        self.east_west_queue = 0
        self.ns_rate = ns_rate  # average cars per step for N-S
        self.ew_rate = ew_rate  # average cars per step for E-W

    def simulate_step(self):
        # Use Poisson-like distribution for arrivals
        ns_arrivals = sum(1 for _ in range(3) if random.random() < self.ns_rate / 3)
        ew_arrivals = sum(1 for _ in range(3) if random.random() < self.ew_rate / 3)
        self.north_south_queue += ns_arrivals
        self.east_west_queue += ew_arrivals
        return ns_arrivals, ew_arrivals

    def __str__(self) -> str:
        return (
            f"N-S queue={self.north_south_queue}, "
            f"E-W queue={self.east_west_queue}"
        )
