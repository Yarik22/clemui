import tkinter as tk
from clemui._base import _SignalWidget
from clemui.signal import Signal
from clemui.theme import theme


class Slider(_SignalWidget):
    def __init__(self, master=None, value=None, **kwargs):
        super().__init__()
        self._value_signal = None

        if isinstance(value, Signal):
            self._value_signal = value
            initial = value.value
        else:
            initial = value

        kwargs.pop('value', None)
        kwargs.setdefault('bg', theme.slider_bg)
        kwargs.setdefault('fg', theme.slider_fg)
        kwargs.setdefault('troughcolor', theme.slider_trough)
        kwargs.setdefault('font', theme.slider_font)
        kwargs.setdefault('relief', 'flat')
        kwargs.setdefault('highlightthickness', 0)

        tk_kwargs = self._bind_props(kwargs)
        self.widget = tk.Scale(master=master, **tk_kwargs)

        if self._value_signal is not None:
            self.widget.set(initial if initial is not None else 0)
            cb = lambda v: self.widget.set(v)
            self._callbacks.append((self._value_signal, cb))
            self._value_signal.watch(cb)
            self.widget.config(command=self._on_change)

        self._bind_destroy_cleanup()

    def _on_change(self, val):
        if self._value_signal is not None:
            self._value_signal.set(int(float(val)))
