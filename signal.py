class Signal:
    def __init__(self, value):
        self._value = value
        self._observers = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if self._value != new_value:
            self._value = new_value
            self._notify()

    def set(self, new_value):
        self.value = new_value

    def watch(self, callback):
        self._observers.append(callback)

    def unwatch(self, callback):
        self._observers.remove(callback)

    def _notify(self):
        for callback in self._observers:
            callback(self._value)

    def __repr__(self):
        return f"Signal({self._value!r})"
