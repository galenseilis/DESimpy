# Overview

This path is for computational examples of using DESimpy to emulate the behaviour of shown in SimPy's examples.

## Event latency

From the repository root, run `uv run python examples/simpy/latency.py`.
The sender sends every 5 time units, while each message takes 10 units to
arrive. The first two messages are already in flight before the first
arrival at time 15. The simulation stops before events at time 100, so the
last delivery shown is for the message sent at 85 and received at 95.
