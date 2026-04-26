import pygame
import pygame_gui
import sys
import random
from .controller import TrafficController
from .traffic_light import Direction, LightState

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
ROAD_WIDTH = 100
LIGHT_RADIUS = 20
CAR_SIZE = (40, 20)
BUS_SIZE = (65, 24)
CAR_SPEED = 5

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

class Car:
    def __init__(self, direction, position, vehicle_type="car"):
        self.direction = direction  # 'ns' or 'ew'
        self.position = list(position)
        self.vehicle_type = vehicle_type
        self.size = BUS_SIZE if vehicle_type == "bus" else CAR_SIZE
        self.color = (
            (36, 98, 179)
            if vehicle_type == "bus"
            else (random.randint(40, 220), random.randint(40, 220), random.randint(40, 220))
        )

    def move(self):
        if self.direction == 'ns':
            self.position[1] += CAR_SPEED
        else:
            self.position[0] += CAR_SPEED

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.position[0], self.position[1], self.size[0], self.size[1]))
        if self.vehicle_type == "bus":
            font = pygame.font.Font(None, 18)
            label = font.render("BUS", True, WHITE)
            screen.blit(label, (self.position[0] + 14, self.position[1] + 5))

def draw_intersection(screen):
    # Roads
    pygame.draw.rect(screen, GRAY, (SCREEN_WIDTH//2 - ROAD_WIDTH//2, 0, ROAD_WIDTH, SCREEN_HEIGHT))  # Vertical
    pygame.draw.rect(screen, GRAY, (0, SCREEN_HEIGHT//2 - ROAD_WIDTH//2, SCREEN_WIDTH, ROAD_WIDTH))  # Horizontal

def draw_signal(screen, position, active_state, label):
    x, y = position
    states = [LightState.RED, LightState.YELLOW, LightState.GREEN]
    colors = {
        LightState.RED: RED,
        LightState.YELLOW: YELLOW,
        LightState.GREEN: GREEN,
    }
    for index, state in enumerate(states):
        color = colors[state] if active_state == state else (55, 55, 55)
        pygame.draw.circle(screen, color, (x, y + index * 34), LIGHT_RADIUS)
    font = pygame.font.Font(None, 20)
    text = font.render(label, True, BLACK)
    screen.blit(text, (x - 16, y + 105))


def draw_lights(screen, traffic_light):
    center_x, center_y = SCREEN_WIDTH//2, SCREEN_HEIGHT//2
    draw_signal(
        screen,
        (center_x + 72, center_y - ROAD_WIDTH//2 - 112),
        traffic_light.get_state(Direction.NORTH_SOUTH),
        "N-S",
    )
    draw_signal(
        screen,
        (center_x - ROAD_WIDTH//2 - 82, center_y + 24),
        traffic_light.get_state(Direction.EAST_WEST),
        "E-W",
    )

def is_in_intersection(car):
    center_x, center_y = SCREEN_WIDTH//2, SCREEN_HEIGHT//2
    if car.direction == 'ns':
        return center_y - ROAD_WIDTH//2 < car.position[1] < center_y + ROAD_WIDTH//2
    else:
        return center_x - ROAD_WIDTH//2 < car.position[0] < center_x + ROAD_WIDTH//2


def has_crossed_stop_line(car):
    center_x, center_y = SCREEN_WIDTH//2, SCREEN_HEIGHT//2
    if car.direction == 'ns':
        stop_line = center_y - ROAD_WIDTH//2
        vehicle_front = car.position[1] + car.size[1]
        return vehicle_front > stop_line

    stop_line = center_x - ROAD_WIDTH//2
    vehicle_front = car.position[0] + car.size[0]
    return vehicle_front > stop_line

def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("AI Traffic Light Simulation")
    clock = pygame.time.Clock()
    manager = pygame_gui.UIManager((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Buttons
    add_ns_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((10, 10), (150, 30)), text="Add N-S Car", manager=manager)
    add_ew_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((170, 10), (150, 30)), text="Add E-W Car", manager=manager)
    add_ns_bus_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((330, 10), (150, 30)), text="Add N-S Bus", manager=manager)
    add_ew_bus_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((490, 10), (150, 30)), text="Add E-W Bus", manager=manager)

    controller = TrafficController()
    cars = []
    running = True
    step_timer = 0
    STEP_INTERVAL = 60

    while running:
        time_delta = clock.tick(60) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == add_ns_button:
                    controller.sensors.north_south_queue += 1
                    queue_position = controller.sensors.total_north_south_queue()
                    cars.append(Car('ns', (SCREEN_WIDTH//2 - ROAD_WIDTH//2 + 30, SCREEN_HEIGHT//2 - ROAD_WIDTH//2 - queue_position * CAR_SIZE[1])))
                elif event.ui_element == add_ew_button:
                    controller.sensors.east_west_queue += 1
                    queue_position = controller.sensors.total_east_west_queue()
                    cars.append(Car('ew', (SCREEN_WIDTH//2 - ROAD_WIDTH//2 - queue_position * CAR_SIZE[0], SCREEN_HEIGHT//2 - ROAD_WIDTH//2 + 30)))
                elif event.ui_element == add_ns_bus_button:
                    controller.sensors.north_south_buses += 1
                    queue_position = controller.sensors.total_north_south_queue()
                    cars.append(Car('ns', (SCREEN_WIDTH//2 - ROAD_WIDTH//2 + 20, SCREEN_HEIGHT//2 - ROAD_WIDTH//2 - queue_position * BUS_SIZE[1]), "bus"))
                elif event.ui_element == add_ew_bus_button:
                    controller.sensors.east_west_buses += 1
                    queue_position = controller.sensors.total_east_west_queue()
                    cars.append(Car('ew', (SCREEN_WIDTH//2 - ROAD_WIDTH//2 - queue_position * BUS_SIZE[0], SCREEN_HEIGHT//2 - ROAD_WIDTH//2 + 28), "bus"))
            manager.process_events(event)

        manager.update(time_delta)

        screen.fill(WHITE)

        step_timer += 1
        if step_timer >= STEP_INTERVAL:
            step_timer = 0
            controller.step()

        # Move cars based on their direction and the current light
        for car in cars[:]:
            can_move = has_crossed_stop_line(car) or \
                       is_in_intersection(car) or \
                       (car.direction == 'ns' and controller.light.is_green(Direction.NORTH_SOUTH)) or \
                       (car.direction == 'ew' and controller.light.is_green(Direction.EAST_WEST))
            if can_move:
                car.move()
            if car.position[1] > SCREEN_HEIGHT or car.position[0] > SCREEN_WIDTH:
                cars.remove(car)

        draw_intersection(screen)
        draw_lights(screen, controller.light)

        for car in cars:
            car.draw(screen)

        # Display status
        font = pygame.font.Font(None, 24)
        status_text = (
            f"{controller.light} | "
            f"N-S cars: {controller.sensors.north_south_queue} buses: {controller.sensors.north_south_buses} | "
            f"E-W cars: {controller.sensors.east_west_queue} buses: {controller.sensors.east_west_buses}"
        )
        status_surf = font.render(status_text, True, BLACK)
        screen.blit(status_surf, (10, 50))

        manager.draw_ui(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
