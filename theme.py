_DARK = {
    'primary': "#2E2E2E",
    'secondary': "#B5A642",
    'tertiary': "#8C2727",
    'neutral': "#E9E1D4",
    'grey': "#7A7A7A",
    'entry_bg': "#FFFFFF",
    'canvas_bg': "#FFFFFF",
}

_LIGHT = {
    'primary': "#E9E1D4",
    'secondary': "#B5A642",
    'tertiary': "#8C2727",
    'neutral': "#2E2E2E",
    'grey': "#AAAAAA",
    'entry_bg': "#FFFFFF",
    'canvas_bg': "#FFFFFF",
}


class Theme:
    def __init__(self):
        self._mode = "dark"
        self._apply(self._mode)

    @property
    def mode(self):
        return self._mode

    def set_mode(self, mode):
        if mode not in ("dark", "light"):
            raise ValueError(f"Unknown mode: {mode}")
        if mode == self._mode:
            return
        self._mode = mode
        self._apply(mode)

    def toggle_mode(self):
        self.set_mode("light" if self._mode == "dark" else "dark")

    def _apply(self, mode):
        p = _LIGHT if mode == "light" else _DARK
        self.primary = p['primary']
        self.secondary = p['secondary']
        self.tertiary = p['tertiary']
        self.neutral = p['neutral']
        self.grey = p['grey']

        self.font_family = "Courier New"
        self.font_size = 10
        self.font_size_small = 9

        self.button_bg = self.primary
        self.button_fg = self.neutral
        self.button_font = (self.font_family, self.font_size)
        self.button_relief = "flat"
        self.button_cursor = "hand2"

        self.label_fg = self.primary
        self.label_font = (self.font_family, self.font_size)
        self.label_title_font = (self.font_family, 11, "bold")

        self.frame_bg = self.neutral

        self.slider_bg = self.neutral
        self.slider_fg = self.primary
        self.slider_trough = self.grey
        self.slider_font = (self.font_family, self.font_size_small)

        self.checkbox_bg = self.neutral
        self.checkbox_fg = self.primary
        self.checkbox_selectcolor = self.neutral
        self.checkbox_font = (self.font_family, self.font_size)

        self.entry_fg = self.primary
        self.entry_font = (self.font_family, self.font_size)
        self.entry_bg = p['entry_bg']

        self.canvas_bg = p['canvas_bg']

        self.window_bg = self.neutral


theme = Theme()
