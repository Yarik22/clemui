import tkinter as tk
from clemui.signal import Signal


class _SignalWidget:
    def __init__(self):
        self._callbacks = []
        self.widget = None

    def _bind_props(self, kwargs):
        tk_kwargs = {}
        for key, value in kwargs.items():
            if isinstance(value, Signal):
                tk_kwargs[key] = value.value
                cb = lambda v, k=key: self._safe_config(**{k: v})
                self._callbacks.append((value, cb))
                value.watch(cb)
            else:
                tk_kwargs[key] = value
        return tk_kwargs

    def _safe_config(self, **kwargs):
        try:
            self.widget.config(**kwargs)
        except tk.TclError:
            pass

    def _bind_destroy_cleanup(self):
        self.widget.bind('<Destroy>', self._on_destroy, add=True)

    def _on_destroy(self, event):
        if event.widget is not self.widget:
            return
        self._cleanup()

    def _cleanup(self):
        for signal, cb in self._callbacks:
            try:
                signal.unwatch(cb)
            except (ValueError, RuntimeError):
                pass
        self._callbacks.clear()

    def destroy(self):
        self._cleanup()
        if self.widget:
            try:
                self.widget.destroy()
            except tk.TclError:
                pass

    def __getattr__(self, name):
        return getattr(self.widget, name)

    def __del__(self):
        self._cleanup()
