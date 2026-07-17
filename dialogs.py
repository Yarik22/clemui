import tkinter.filedialog as fd
import tkinter.simpledialog as sd


def prompt(title, label="", default=""):
    return sd.askstring(title, label, initialvalue=default)


def open_image(title="Open Image"):
    return fd.askopenfilename(
        title=title,
        filetypes=[("Images", "*.png *.jpg *.jpeg *.gif *.bmp *.tiff *.webp"), ("All Files", "*.*")]
    )


def save_image(title="Save Image", defaultextension=".png", initialfile=None):
    return fd.asksaveasfilename(
        title=title,
        defaultextension=defaultextension,
        initialfile=initialfile,
        filetypes=[
            ("PNG", "*.png"),
            ("JPEG", "*.jpg"),
            ("BMP", "*.bmp"),
            ("WebP", "*.webp"),
            ("All Files", "*.*"),
        ]
    )


def open_text(title="Open Text File"):
    return fd.askopenfilename(
        title=title,
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )


def save_audio(title="Save Audio", defaultextension=".mp3", initialfile=None):
    return fd.asksaveasfilename(
        title=title,
        defaultextension=defaultextension,
        initialfile=initialfile,
        filetypes=[
            ("MP3 Audio", "*.mp3"),
            ("WAV Audio", "*.wav"),
            ("All Files", "*.*"),
        ]
    )


def save_text(title="Save Text File", defaultextension=".txt", initialfile=None):
    return fd.asksaveasfilename(
        title=title,
        defaultextension=defaultextension,
        initialfile=initialfile,
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*"),
        ]
    )
