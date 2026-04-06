import random


class IntersectionSensors:
    def __init__(self):
        self.north_south_queue = 0
        self.east_west_queue = 0
        self.pedestrian_waiting = False

    def simulate_step(self):
        self.north_south_queue += random.randint(0, 3)
        self.east_west_queue += random.randint(0, 3)
        if random.random() < 0.2:
            self.pedestrian_waiting = True

    def reset_pedestrian(self):
        self.pedestrian_waiting = False

    def __str__(self) -> str:
        return (
            f"N-S queue={self.north_south_queue}, "
            f"E-W queue={self.east_west_queue}, "
            f"pedestrian_waiting={self.pedestrian_waiting}"
        )
