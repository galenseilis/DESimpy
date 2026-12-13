"""Regression tests for event-queue ordering invariants."""

from __future__ import annotations

import heapq

import pytest

from desimpy import Event, Environment


def _drain_event_times(environment: Environment) -> list[float]:
    times = []
    while environment.event_queue:
        event_time, _ = heapq.heappop(environment.event_queue)
        times.append(event_time)
    return times


def test_cancel_next_event_by_condition_keeps_heap_order() -> None:
    environment = Environment()
    for time in [1, 2, 3, 10, 11, 12, 4, 13, 14]:
        environment.schedule(Event(time))

    environment.cancel_next_event_by_condition(lambda _, event: event.time == 2)

    times = _drain_event_times(environment)
    assert times == sorted(times)


def test_cancel_all_events_by_condition_keeps_heap_order() -> None:
    environment = Environment()
    for time in [1, 2, 3, 10, 11, 12, 4, 13, 14]:
        environment.schedule(Event(time))

    environment.cancel_all_events_by_condition(
        lambda _, event: event.time in {2, 11, 13}
    )

    times = _drain_event_times(environment)
    assert times == sorted(times)
    assert times == [1, 3, 4, 10, 12, 14]


def test_stepping_stays_chronological_after_conditional_cancellation() -> None:
    environment = Environment()
    for time in [1, 2, 3, 10, 11, 12, 4, 13, 14]:
        environment.schedule(Event(time))

    environment.cancel_next_event_by_condition(lambda _, event: event.time == 2)

    stepped = []
    while environment.event_queue:
        stepped.append(environment.step().time)

    assert stepped == sorted(stepped)
    assert stepped == [1, 3, 4, 10, 11, 12, 13, 14]


def test_schedule_rejects_events_before_current_time_after_run() -> None:
    environment = Environment()
    environment.timeout(10, action=lambda: None)
    environment.run_until_max_time(10)

    with pytest.raises(ValueError):
        environment.timeout(-5, action=lambda: None)


def test_schedule_allows_events_at_current_time() -> None:
    environment = Environment()
    environment.timeout(5, action=lambda: None)
    environment.run_until_max_time(5)

    # A zero-delay event is scheduled at the current time, not before it.
    environment.timeout(0, action=lambda: None)
    assert environment.peek() == environment.current_time
