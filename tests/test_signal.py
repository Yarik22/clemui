from clemui import Signal


def test_signal_initial_value():
    s = Signal(0)
    assert s.value == 0


def test_signal_set():
    s = Signal(0)
    s.set(1)
    assert s.value == 1


def test_signal_property():
    s = Signal(0)
    s.value = 42
    assert s.value == 42


def test_signal_notifies():
    log = []
    s = Signal(0)
    s.watch(lambda v: log.append(v))
    s.set(1)
    assert log == [1]


def test_signal_no_notify_on_same_value():
    log = []
    s = Signal(0)
    s.watch(lambda v: log.append(v))
    s.set(0)
    assert log == []


def test_signal_unwatch():
    log = []
    s = Signal(0)
    cb = lambda v: log.append(v)
    s.watch(cb)
    s.set(1)
    s.unwatch(cb)
    s.set(2)
    assert log == [1]


def test_signal_multiple_observers():
    log1, log2 = [], []
    s = Signal(0)
    s.watch(lambda v: log1.append(v))
    s.watch(lambda v: log2.append(v))
    s.set(99)
    assert log1 == [99]
    assert log2 == [99]


def test_signal_repr():
    s = Signal(42)
    assert repr(s) == "Signal(42)"
