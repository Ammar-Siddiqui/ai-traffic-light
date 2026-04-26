import unittest
from src.controller import TrafficController
from src.traffic_light import Direction, LightState


class ControllerTests(unittest.TestCase):
    def test_initial_state(self):
        controller = TrafficController()
        self.assertEqual(
            controller.light.get_state(Direction.NORTH_SOUTH),
            LightState.GREEN,
        )
        self.assertEqual(
            controller.light.get_state(Direction.EAST_WEST),
            LightState.RED,
        )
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

    def test_step_serves_only_active_direction(self):
        controller = TrafficController(
            ns_rate=0,
            ew_rate=0,
            initial_ns_queue=4,
            initial_ew_queue=1,
        )

        controller.step()

        self.assertEqual(controller.light.state, LightState.GREEN)
        self.assertEqual(controller.sensors.north_south_queue, 2)
        self.assertEqual(controller.sensors.east_west_queue, 1)
        self.assertEqual(controller.metrics["vehicles_served"], 2)

    def test_pedestrian_request_switches_through_yellow(self):
        controller = TrafficController(
            ns_rate=0,
            ew_rate=0,
            initial_ns_queue=4,
            initial_ew_queue=0,
            min_green_steps=0,
        )
        controller.sensors.pedestrian_waiting = True

        controller.step()

        self.assertEqual(
            controller.light.get_state(Direction.NORTH_SOUTH),
            LightState.YELLOW,
        )
        self.assertTrue(controller.sensors.pedestrian_waiting)

        controller.step()
        controller.step()

        self.assertEqual(
            controller.light.get_state(Direction.EAST_WEST),
            LightState.GREEN,
        )
        self.assertFalse(controller.sensors.pedestrian_waiting)

    def test_bus_priority_can_pull_green_to_east_west(self):
        controller = TrafficController(
            ns_rate=0,
            ew_rate=0,
            initial_ns_queue=2,
            initial_ew_queue=0,
            min_green_steps=0,
        )
        controller.sensors.east_west_buses = 1

        controller.step()

        self.assertEqual(
            controller.light.get_state(Direction.NORTH_SOUTH),
            LightState.YELLOW,
        )

        controller.step()
        controller.step()

        self.assertEqual(
            controller.light.get_state(Direction.EAST_WEST),
            LightState.GREEN,
        )
        self.assertEqual(controller.sensors.east_west_buses, 0)
        self.assertEqual(controller.metrics["buses_served"], 1)

    def test_seeded_controller_is_reproducible(self):
        first = TrafficController(seed=7)
        second = TrafficController(seed=7)

        first_arrivals = [first.step() for _ in range(5)]
        second_arrivals = [second.step() for _ in range(5)]

        self.assertEqual(first_arrivals, second_arrivals)


if __name__ == "__main__":
    unittest.main()
