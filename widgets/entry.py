import tkinter as tk
from clemui._base import _SignalWidget
from clemui.signal import Signal
from clemui.theme import theme


class Entry(_SignalWidget):
    def __init__(self, master=None, **kwargs):
        super().__init__()
        self._var = tk.StringVar()

        text_signal = kwargs.pop('text', None)
        if isinstance(text_signal, Signal):
            self._var.set(text_signal.value)
            cb = lambda v: self._var.set(v)
            self._callbacks.append((text_signal, cb))
            text_signal.watch(cb)
            self._var.trace_add('write', lambda *_: text_signal.set(self._var.get()))

        kwargs.setdefault('fg', theme.entry_fg)
        kwargs.setdefault('font', theme.entry_font)
        kwargs.setdefault('bg', theme.entry_bg)
        kwargs.setdefault('relief', 'flat')
        tk_kwargs = self._bind_props(kwargs)
        tk_kwargs.setdefault('textvariable', self._var)
        self.widget = tk.Entry(master=master, **tk_kwargs)
        self._bind_destroy_cleanup()

    def get(self):
        return self.widget.get()
