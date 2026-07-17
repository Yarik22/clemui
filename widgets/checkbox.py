import tkinter as tk
from clemui._base import _SignalWidget
from clemui.signal import Signal
from clemui.theme import theme


class Checkbox(_SignalWidget):
    def __init__(self, master=None, variable=None, **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.checkbox_bg)
        kwargs.setdefault('fg', theme.checkbox_fg)
        kwargs.setdefault('font', theme.checkbox_font)
        kwargs.setdefault('selectcolor', theme.checkbox_selectcolor)
        kwargs.setdefault('relief', 'flat')
        kwargs.setdefault('anchor', 'w')
        self._tk_var = tk.BooleanVar()
        self._variable_signal = None

        if isinstance(variable, Signal):
            self._variable_signal = variable
            self._tk_var.set(bool(variable.value))
            cb = lambda v: self._tk_var.set(bool(v))
            self._callbacks.append((variable, cb))
            variable.watch(cb)
            self._tk_var.trace_add('write', lambda *_: variable.set(self._tk_var.get()))

        kwargs.pop('variable', None)

        tk_kwargs = self._bind_props(kwargs)
        tk_kwargs['variable'] = self._tk_var
        self.widget = tk.Checkbutton(master=master, **tk_kwargs)
        self._bind_destroy_cleanup()
