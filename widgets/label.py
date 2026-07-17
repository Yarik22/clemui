import tkinter as tk
from clemui._base import _SignalWidget
from clemui.theme import theme


class Label(_SignalWidget):
    def __init__(self, master=None, **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.frame_bg)
        kwargs.setdefault('fg', theme.label_fg)
        kwargs.setdefault('font', theme.label_font)
        kwargs.setdefault('anchor', 'w')
        tk_kwargs = self._bind_props(kwargs)
        self.widget = tk.Label(master=master, **tk_kwargs)
        self._bind_destroy_cleanup()
