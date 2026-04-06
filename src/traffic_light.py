from enum import Enum, auto


class LightState(Enum):
    RED = auto()
    GREEN = auto()
    YELLOW = auto()


class TrafficLight:
    def __init__(self, initial_state: LightState = LightState.RED):
        self.state = initial_state
        self.timer = 0

    def set_state(self, new_state: LightState):
        if self.state != new_state:
            self.state = new_state
            self.timer = 0

    def tick(self):
        self.timer += 1

    def __str__(self) -> str:
        return self.state.name
