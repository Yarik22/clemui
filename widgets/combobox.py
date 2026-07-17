import tkinter as tk
from tkinter import ttk
from clemui._base import _SignalWidget
from clemui.signal import Signal
from clemui.theme import theme


class ComboBox(_SignalWidget):
    _styled = False

    def __init__(self, master=None, values=None, value=None, **kwargs):
        super().__init__()
        self._tk_var = tk.StringVar()
        self._value_signal = None
        self._values_signal = None

        if isinstance(value, Signal):
            self._value_signal = value
            self._tk_var.set(str(value.value) if value.value is not None else '')
            cb = lambda v: self._tk_var.set(str(v) if v is not None else '')
            self._callbacks.append((value, cb))
            value.watch(cb)
            self._tk_var.trace_add('write', lambda *_: value.set(self._tk_var.get()))

        kwargs.pop('value', None)

        if isinstance(values, Signal):
            self._values_signal = values
            raw_values = values.value
        else:
            raw_values = values

        kwargs.pop('values', None)

        if not ComboBox._styled:
            style = ttk.Style()
            style.theme_use('clam')
            style.configure('TCombobox',
                fieldbackground=theme.entry_bg,
                background=theme.button_bg,
                foreground=theme.primary,
                arrowcolor=theme.primary,
                selectbackground=theme.primary,
                selectforeground=theme.neutral,
                font=theme.entry_font,
                relief='flat',
            )
            style.map('TCombobox',
                fieldbackground=[('readonly', theme.frame_bg)],
                foreground=[('readonly', theme.primary)],
            )
            ComboBox._styled = True

        tk_kwargs = self._bind_props(kwargs)
        tk_kwargs['textvariable'] = self._tk_var
        self.widget = ttk.Combobox(master=master, values=list(raw_values) if raw_values else None, **tk_kwargs)
        self._bind_destroy_cleanup()

        if self._values_signal is not None:
            cb = lambda v: self._update_values(v)
            self._callbacks.append((self._values_signal, cb))
            self._values_signal.watch(cb)

    def _update_values(self, raw_values):
        items = list(raw_values) if raw_values else []
        self.widget['values'] = items
        if self._tk_var.get() not in items and items:
            self._tk_var.set(items[0])
