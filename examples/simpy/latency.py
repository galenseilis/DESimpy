"""
Model SimPy's Event Latency example with independent delivery events.

https://simpy.readthedocs.io/en/stable/examples/latency.html
"""

from desimpy import Environment


def main() -> None:
    """Send every five time units and print each delivery before time 100."""
    env = Environment()
    interval = 5
    latency = 10

    def send() -> None:
        sent_at = env.current_time

        def receive() -> None:
            print(f"Sent at {sent_at}, received at {env.current_time}")

        # Start the next send without waiting for this message to arrive.
        env.timeout(latency, action=receive)
        env.timeout(interval, action=send)

    env.timeout(interval, action=send)
    env.run_until_max_time(100)


if __name__ == "__main__":
    main()
