from desimpy import Event, Environment


def test_next_by_time():
    event0 = Event(-1)
    event1 = Event(0)
    event2 = Event(1)

    env = Environment()

    env.schedule(event0)
    env.schedule(event1)
    env.schedule(event2)

    # NOTE: Cases related to t=-1
    assert env.peek_by_condition(lambda env, event: event.time < -1) is None
    assert env.peek_by_condition(lambda env, event: event.time <= -1) == -1
    assert env.peek_by_condition(lambda env, event: event.time == -1) == -1
    assert env.peek_by_condition(lambda env, event: event.time >= -1) == -1
    assert env.peek_by_condition(lambda env, event: event.time > -1) == 0

    # NOTE: Cases related to t=0
    assert env.peek_by_condition(lambda env, event: event.time < 0) == -1
    assert env.peek_by_condition(lambda env, event: event.time <= 0) == -1
    assert env.peek_by_condition(lambda env, event: event.time == 0) == 0
    assert env.peek_by_condition(lambda env, event: event.time >= 0) == 0
    assert env.peek_by_condition(lambda env, event: event.time > 0) == 1

    # NOTE: Cases related to t=1
    assert env.peek_by_condition(lambda env, event: event.time < 1) == -1
    assert env.peek_by_condition(lambda env, event: event.time <= 1) == -1
    assert env.peek_by_condition(lambda env, event: event.time == 1) == 1
    assert env.peek_by_condition(lambda env, event: event.time >= 1) == 1
    assert env.peek_by_condition(lambda env, event: event.time > 1) is None


def test_next_by_if_action():
    event0 = Event(0, action=None)
    event1 = Event(0, action=lambda: None)
    event2 = Event(0, action=lambda: 2018)

    env = Environment()

    env.schedule(event0)
    env.schedule(event1)
    env.schedule(event2)

    condition0 = lambda env, event: event.action() is None
    assert condition0(env, event0) == True
    assert condition0(env, event1) == True
    assert condition0(env, event2) == False
    assert env.peek_by_condition(condition0) == 0

    condition1 = lambda env, event: event.action() == 2018
    assert condition1(env, event0) == False
    assert condition1(env, event1) == False
    assert condition1(env, event2) == True
    assert env.peek_by_condition(condition1) == 0

    condition2 = lambda env, event: event.action == 2018
    assert condition2(env, event0) == False
    assert condition2(env, event1) == False
    assert condition2(env, event2) == False
    assert env.peek_by_condition(condition2) is None


def test_peek_by_condition_empty_queue():
    env = Environment()
    assert env.peek_by_condition(lambda env, event: True) is None
    assert env.peek_by_condition(lambda env, event: False) is None


def test_peek_returns_earliest_matching_event_not_heap_order():
    env = Environment()
    env.schedule(Event(10))
    env.schedule(Event(1))
    env.schedule(Event(5))

    assert env.peek_by_condition(lambda env, event: event.time > 2) == 5
