import tkinter as tk
from clemui._base import _SignalWidget
from clemui.theme import theme


class VBox(_SignalWidget):
    _child_pack_opts = {'side': 'top', 'fill': 'x'}

    def __init__(self, master=None, spacing=0, **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.frame_bg)
        self.widget = tk.Frame(master=master, **kwargs)
        self._bind_destroy_cleanup()
        if spacing:
            self._child_pack_opts = {**self._child_pack_opts, 'pady': (0, spacing)}


class HBox(_SignalWidget):
    _child_pack_opts = {'side': 'left', 'fill': 'y'}

    def __init__(self, master=None, spacing=0, **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.frame_bg)
        self.widget = tk.Frame(master=master, **kwargs)
        self._bind_destroy_cleanup()
        if spacing:
            self._child_pack_opts = {**self._child_pack_opts, 'padx': (0, spacing)}


class Padding(_SignalWidget):
    def __init__(self, master=None, padx=0, pady=0, **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.frame_bg)
        self._child_pack_opts = {'padx': padx, 'pady': pady}
        self.widget = tk.Frame(master=master, **kwargs)
        self._bind_destroy_cleanup()
