import tkinter as tk
from clemui._base import _SignalWidget
from clemui.theme import theme


class Text(_SignalWidget):
    def __init__(self, master=None, height=12, width=60, wrap='word', **kwargs):
        super().__init__()
        kwargs.setdefault('bg', theme.entry_bg)
        kwargs.setdefault('fg', theme.primary)
        kwargs.setdefault('font', theme.entry_font)
        kwargs.setdefault('insertbackground', theme.primary)
        tk_kwargs = self._bind_props(kwargs)

        self.widget = tk.Frame(master=master, bg=theme.frame_bg)

        scrollbar = tk.Scrollbar(self.widget, orient='vertical')
        scrollbar.pack(side='right', fill='y')

        self._text = tk.Text(
            self.widget, height=height, width=width, wrap=wrap,
            yscrollcommand=scrollbar.set, **tk_kwargs,
        )
        self._text.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self._text.yview)

        self._bind_destroy_cleanup()

    def get_text(self):
        return self._text.get('1.0', 'end-1c')

    def set_text(self, text):
        self._text.delete('1.0', 'end')
        self._text.insert('1.0', text)
