from enum import Enum, auto


class LightState(Enum):
    RED = auto()
    GREEN = auto()
    YELLOW = auto()


class Direction(Enum):
    NORTH_SOUTH = auto()
    EAST_WEST = auto()

    def label(self):
        if self == Direction.NORTH_SOUTH:
            return "N-S"
        return "E-W"


class TrafficLight:
    def __init__(self, initial_direction: Direction = Direction.NORTH_SOUTH):
        self.ns_state = LightState.RED
        self.ew_state = LightState.RED
        self.active_direction = None
        self.timer = 0
        self.set_green(initial_direction)

    @property
    def state(self):
        return self.ns_state

    def set_state(self, new_state: LightState):
        if new_state == LightState.GREEN:
            self.set_green(Direction.NORTH_SOUTH)
        elif new_state == LightState.YELLOW:
            self.set_yellow(Direction.NORTH_SOUTH)
        else:
            self.set_green(Direction.EAST_WEST)

    def get_state(self, direction: Direction):
        if direction == Direction.NORTH_SOUTH:
            return self.ns_state
        return self.ew_state

    def is_green(self, direction: Direction):
        return self.get_state(direction) == LightState.GREEN

    def is_yellow(self):
        return self.ns_state == LightState.YELLOW or self.ew_state == LightState.YELLOW

    def set_green(self, direction: Direction):
        if direction == Direction.NORTH_SOUTH:
            self.ns_state = LightState.GREEN
            self.ew_state = LightState.RED
        else:
            self.ns_state = LightState.RED
            self.ew_state = LightState.GREEN
        self.active_direction = direction
        self.timer = 0

    def set_yellow(self, direction: Direction):
        if direction == Direction.NORTH_SOUTH:
            self.ns_state = LightState.YELLOW
            self.ew_state = LightState.RED
        else:
            self.ns_state = LightState.RED
            self.ew_state = LightState.YELLOW
        self.active_direction = direction
        self.timer = 0

    def tick(self):
        self.timer += 1

    def __str__(self) -> str:
        return f"N-S={self.ns_state.name}, E-W={self.ew_state.name}"
