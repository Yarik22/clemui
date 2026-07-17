import tkinter as tk
from clemui._base import _SignalWidget
from clemui.theme import theme


class Menu(_SignalWidget):
    def __init__(self, master=None, **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.window_bg)
        kwargs.setdefault('fg', theme.primary)
        kwargs.setdefault('font', theme.label_font)
        tk_kwargs = self._bind_props(kwargs)
        self.widget = tk.Menu(master=master, **tk_kwargs)
        self._bind_destroy_cleanup()
