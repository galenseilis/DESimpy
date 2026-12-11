from __future__ import annotations

from desimpy import Environment, Event


def test_run_until_given_event_stops_when_target_elapses() -> None:
    env = Environment()
    target = Event(1.0)
    after = Event(2.0)
    env.schedule(target)
    env.schedule(after)

    env.run_until_given_event(target)

    assert env.current_time == 1.0
    assert env.event_queue == [(2.0, after)]


def test_run_until_given_event_stops_without_logging() -> None:
    env = Environment()
    target = Event(1.0)
    after = Event(2.0)
    env.schedule(target)
    env.schedule(after)

    env.run_until_given_event(target, logging=False)

    assert env.current_time == 1.0
    assert env.event_queue == [(2.0, after)]
    assert env.event_log == []


def test_run_until_given_event_stops_when_target_filtered_out() -> None:
    env = Environment()
    target = Event(1.0, context={"kind": "target"})
    after = Event(2.0, context={"kind": "after"})
    env.schedule(target)
    env.schedule(after)

    env.run_until_given_event(
        target,
        logging=lambda event: event.context.get("kind") != "target",
    )

    assert env.current_time == 1.0
    assert env.event_queue == [(2.0, after)]
    assert [event.context["kind"] for event in env.event_log] == []
