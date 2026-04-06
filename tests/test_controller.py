import unittest
from src.controller import TrafficController
from src.traffic_light import LightState


class ControllerTests(unittest.TestCase):
    def test_initial_state(self):
        controller = TrafficController()
        self.assertEqual(controller.light.state, LightState.RED)
        self.assertEqual(controller.sensors.north_south_queue, 0)
        self.assertEqual(controller.sensors.east_west_queue, 0)

    def test_decision_preference(self):
        controller = TrafficController()
        controller.sensors.north_south_queue = 5
        controller.sensors.east_west_queue = 1
        decision = controller.decide()
        self.assertEqual(decision, LightState.GREEN)

    def test_pedestrian_blocks_green(self):
        controller = TrafficController()
        controller.sensors.pedestrian_waiting = True
        controller.sensors.north_south_queue = 10
        controller.sensors.east_west_queue = 0
        decision = controller.decide()
        self.assertEqual(decision, LightState.RED)


if __name__ == "__main__":
    unittest.main()
