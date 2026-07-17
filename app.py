import tkinter as tk
from clemui.theme import theme


class App:
    def __init__(self, title="pysignal", width=600, height=400, bg=None, icon=None):
        self.root = tk.Tk()
        self.root.title(title)
        self.root.geometry(f"{width}x{height}")
        self.root.configure(bg=bg or theme.window_bg)
        if icon is not None:
            try:
                from PIL import ImageTk
                photo = ImageTk.PhotoImage(icon)
                self.root.iconphoto(True, photo)
                self._icon_photo = photo
            except ImportError:
                pass
        self._component = None

    def dispatch(self, fn, *args, **kwargs):
        self.root.after_idle(fn, *args, **kwargs)

    def mount(self, component):
        self._component = component
        component._app = self
        component.mount(self.root)

    def run(self):
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.root.destroy()
