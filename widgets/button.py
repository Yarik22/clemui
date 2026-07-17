import tkinter as tk
from clemui._base import _SignalWidget
from clemui.theme import theme


class Button(_SignalWidget):
    def __init__(self, master=None, **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.button_bg)
        kwargs.setdefault('fg', theme.button_fg)
        kwargs.setdefault('font', theme.button_font)
        kwargs.setdefault('relief', theme.button_relief)
        kwargs.setdefault('cursor', theme.button_cursor)
        kwargs.setdefault('padx', 12)
        kwargs.setdefault('pady', 4)
        kwargs.setdefault('activebackground', theme.primary)
        kwargs.setdefault('activeforeground', theme.neutral)
        tk_kwargs = self._bind_props(kwargs)
        self.widget = tk.Button(master=master, **tk_kwargs)
        self._bind_destroy_cleanup()
