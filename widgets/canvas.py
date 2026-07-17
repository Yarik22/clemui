import tkinter as tk
from clemui._base import _SignalWidget
from clemui.signal import Signal
from clemui.theme import theme


class Canvas(_SignalWidget):
    def __init__(self, master=None, image=None, width=None, height=None, fit=True, **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.canvas_bg)
        kwargs.setdefault('highlightthickness', 0)
        self._photo = None
        self._image_id = None
        self._original_image = None
        self._fit = fit
        self._fixed_size = width is not None or height is not None

        tk_kwargs = self._bind_props(kwargs)
        if width is not None:
            tk_kwargs.setdefault('width', width)
        if height is not None:
            tk_kwargs.setdefault('height', height)

        self.widget = tk.Canvas(master=master, **tk_kwargs)

        if fit:
            self.widget.bind('<Configure>', self._on_resize, add=True)

        if isinstance(image, Signal):
            self._image_signal = image
            image.watch(self._display_image)
            if image.value is not None:
                self._display_image(image.value)
        elif image is not None:
            self._display_image(image)

        self._bind_destroy_cleanup()

    def _display_image(self, pil_image):
        if pil_image is None:
            return
        self._original_image = pil_image
        try:
            from PIL import ImageTk
            if self._fit:
                display = self._fit_image(pil_image)
                cw = self.widget.winfo_width()
                ch = self.widget.winfo_height()
            else:
                display = pil_image
                if not self._fixed_size:
                    self.widget.config(width=pil_image.width, height=pil_image.height)
                cw, ch = pil_image.width, pil_image.height

            self._photo = ImageTk.PhotoImage(display)
            if self._image_id:
                self.widget.itemconfig(self._image_id, image=self._photo)
            else:
                self._image_id = self.widget.create_image(cw // 2, ch // 2, image=self._photo)
            if self._fit:
                self.widget.coords(self._image_id, cw // 2, ch // 2)
        except ImportError:
            pass

    def _on_resize(self, event):
        if self._original_image is not None and self._fit:
            try:
                from PIL import ImageTk
                display = self._fit_image(self._original_image)
                cw, ch = event.width, event.height
                self._photo = ImageTk.PhotoImage(display)
                if self._image_id:
                    self.widget.itemconfig(self._image_id, image=self._photo)
                    self.widget.coords(self._image_id, cw // 2, ch // 2)
                else:
                    self._image_id = self.widget.create_image(cw // 2, ch // 2, image=self._photo)
            except ImportError:
                pass

    def _fit_image(self, pil_image):
        cw = self.widget.winfo_width()
        ch = self.widget.winfo_height()
        if cw <= 1 or ch <= 1:
            return pil_image
        img = pil_image.copy()
        img.thumbnail((cw, ch))
        return img
