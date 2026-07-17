import tkinter as tk
from clemui._base import _SignalWidget
from clemui.theme import theme


class Frame(_SignalWidget):
    def __init__(self, master=None, name=None, **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.frame_bg)
        tk_kwargs = self._bind_props(kwargs)
        self.widget = tk.Frame(master=master, **tk_kwargs)
        if name:
            self.widget._custom_name = name
        self._bind_destroy_cleanup()
