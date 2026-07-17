import tkinter as tk
from clemui.signal import Signal


class VNode:
    def __init__(self, type, props=None, children=None, pack=None, **extra_props):
        self.type = type
        self.props = {**(props or {}), **extra_props}
        self.children = children or []
        self.pack = pack or {}

    def __repr__(self):
        return f"VNode({self.type.__name__}, props={self.props}, children={self.children})"


class Component:
    def __init__(self):
        self._tk_widget = None
        self._tk_parent = None
        self._mounted = False
        self._signal_cleanups = []

    def render(self):
        raise NotImplementedError

    def mount(self, parent):
        self._tk_parent = parent
        self._tk_widget = tk.Frame(parent)
        self._tk_widget.pack(fill='both', expand=True)
        self._mounted = True
        self._build()
        self.did_mount()

    def unmount(self):
        self.did_unmount()
        for cleanup in self._signal_cleanups:
            cleanup()
        self._signal_cleanups.clear()
        if self._tk_widget:
            self._tk_widget.destroy()
            self._tk_widget = None
        self._mounted = False

    def did_mount(self):
        pass

    def did_unmount(self):
        pass

    def bind(self, signal):
        if not isinstance(signal, Signal):
            raise TypeError(f"Expected Signal, got {type(signal).__name__}")
        signal.watch(self._on_signal_changed)
        self._signal_cleanups.append(lambda: signal.unwatch(self._on_signal_changed))

    def _on_signal_changed(self, value):
        self.update()

    def update(self):
        if not self._mounted:
            return
        self._clear()
        self._build()

    def _clear(self):
        if not self._tk_widget:
            return
        for child in list(self._tk_widget.winfo_children()):
            child.destroy()

    def _build(self):
        if not self._mounted:
            return
        node = self.render()
        if node is None:
            return
        self._realize(node, self._tk_widget)

    @staticmethod
    def _tk(obj):
        if hasattr(obj, 'widget') and isinstance(obj.widget, tk.Widget):
            return obj.widget
        return obj

    def _realize(self, node, parent, pack_opts=None):
        parent_tk = self._tk(parent)

        if isinstance(node.type, type) and issubclass(node.type, Component):
            instance = node.type(**node.props)
            instance.mount(parent_tk)
            return instance

        props = dict(node.props)
        children = list(node.children)

        props["master"] = parent_tk

        widget = node.type(**props)
        opts = {**(pack_opts or {})}
        opts.update(node.pack)
        self._tk(widget).pack(**opts)

        child_pack_opts = getattr(widget, '_child_pack_opts', None)

        for child in children:
            if isinstance(child, VNode):
                self._realize(child, widget, child_pack_opts)
            elif isinstance(child, Component):
                child.mount(self._tk(widget))

        return widget
