from tkinter import ttk
from clemui._base import _SignalWidget


class Treeview(_SignalWidget):
    def __init__(self, master=None, **kwargs):
        super().__init__()
        tk_kwargs = self._bind_props(kwargs)
        self.widget = ttk.Treeview(master=master, **tk_kwargs)
        self._bind_destroy_cleanup()
