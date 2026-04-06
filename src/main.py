from .controller import TrafficController


def run_simulation(steps=20):
    controller = TrafficController()

    for step in range(1, steps + 1):
        controller.step()
        status = controller.status()
        print(f"Step {step:02}: {status}")

    print("\nSimulation complete")
    print(f"Average delay: {controller.metrics['average_delay']:.2f}")
    print(f"Total vehicles served: {controller.metrics['vehicles_served']}")


if __name__ == "__main__":
    run_simulation(steps=20)
