import pygame
import pygame_gui
import sys
import random
from .controller import TrafficController
from .traffic_light import LightState

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
ROAD_WIDTH = 100
LIGHT_RADIUS = 20
CAR_SIZE = (40, 20)
CAR_SPEED = 5

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

class Car:
    def __init__(self, direction, position):
        self.direction = direction  # 'ns' or 'ew'
        self.position = list(position)
        self.color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    def move(self):
        if self.direction == 'ns':
            self.position[1] += CAR_SPEED
        else:
            self.position[0] += CAR_SPEED

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.position[0], self.position[1], CAR_SIZE[0], CAR_SIZE[1]))

def draw_intersection(screen):
    # Roads
    pygame.draw.rect(screen, GRAY, (SCREEN_WIDTH//2 - ROAD_WIDTH//2, 0, ROAD_WIDTH, SCREEN_HEIGHT))  # Vertical
    pygame.draw.rect(screen, GRAY, (0, SCREEN_HEIGHT//2 - ROAD_WIDTH//2, SCREEN_WIDTH, ROAD_WIDTH))  # Horizontal

def draw_lights(screen, light_state):
    center_x, center_y = SCREEN_WIDTH//2, SCREEN_HEIGHT//2
    # N-S light is above the intersection for the vertical road
    ns_color = GREEN if light_state == LightState.GREEN else RED
    pygame.draw.circle(screen, ns_color, (center_x, center_y - ROAD_WIDTH//2 - 50), LIGHT_RADIUS)
    # E-W light is left of the intersection for the horizontal road
    ew_color = GREEN if light_state == LightState.RED else RED
    pygame.draw.circle(screen, ew_color, (center_x - ROAD_WIDTH//2 - 50, center_y), LIGHT_RADIUS)
    font = pygame.font.Font(None, 20)
    ns_label = font.render("N-S", True, BLACK)
    ew_label = font.render("E-W", True, BLACK)
    screen.blit(ns_label, (center_x + 30, center_y - ROAD_WIDTH//2 - 65))
    screen.blit(ew_label, (center_x - ROAD_WIDTH//2 - 75, center_y - 10))

def is_in_intersection(car):
    center_x, center_y = SCREEN_WIDTH//2, SCREEN_HEIGHT//2
    if car.direction == 'ns':
        return center_y - ROAD_WIDTH//2 < car.position[1] < center_y + ROAD_WIDTH//2
    else:
        return center_x - ROAD_WIDTH//2 < car.position[0] < center_x + ROAD_WIDTH//2

def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("AI Traffic Light Simulation")
    clock = pygame.time.Clock()
    manager = pygame_gui.UIManager((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Buttons
    add_ns_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((10, 10), (150, 30)), text="Add N-S Car", manager=manager)
    add_ew_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((170, 10), (150, 30)), text="Add E-W Car", manager=manager)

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
                    cars.append(Car('ns', (SCREEN_WIDTH//2 - ROAD_WIDTH//2 + 30, SCREEN_HEIGHT//2 - ROAD_WIDTH//2 - controller.sensors.north_south_queue * CAR_SIZE[1])))
                elif event.ui_element == add_ew_button:
                    controller.sensors.east_west_queue += 1
                    cars.append(Car('ew', (SCREEN_WIDTH//2 - ROAD_WIDTH//2 - controller.sensors.east_west_queue * CAR_SIZE[0], SCREEN_HEIGHT//2 - ROAD_WIDTH//2 + 30)))
            manager.process_events(event)

        manager.update(time_delta)

        screen.fill(WHITE)

        step_timer += 1
        if step_timer >= STEP_INTERVAL:
            step_timer = 0
            controller.step()

        # Move cars based on their direction and the current light
        for car in cars[:]:
            can_move = is_in_intersection(car) or \
                       (car.direction == 'ns' and controller.light.state == LightState.GREEN) or \
                       (car.direction == 'ew' and controller.light.state == LightState.RED)
            if can_move:
                car.move()
            if car.position[1] > SCREEN_HEIGHT or car.position[0] > SCREEN_WIDTH:
                cars.remove(car)

        draw_intersection(screen)
        draw_lights(screen, controller.light.state)

        for car in cars:
            car.draw(screen)

        # Display status
        font = pygame.font.Font(None, 24)
        status_text = f"Light: {controller.light.state.name} | N-S Queue: {controller.sensors.north_south_queue} | E-W Queue: {controller.sensors.east_west_queue}"
        status_surf = font.render(status_text, True, BLACK)
        screen.blit(status_surf, (10, 50))

        manager.draw_ui(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()