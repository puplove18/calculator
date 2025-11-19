import customtkinter as ctk
from PIL import Image, ImageSequence, ImageTk
from settings import *


class GIFAnimation(ctk.CTkButton):
    def __init__(self, parent, row, column, gif_path, func, size = (60, 60), color = 'dark_gray'):
        self.frames = []
        img = Image.open(gif_path)

        for frame in ImageSequence.Iterator(img):
            frame = frame.convert('RGBA').resize(size, Image.LANCZOS)
            self.frames.append(ImageTk.PhotoImage(frame))

        self.frame_index = 0
        self.delay = 80

        super().__init__(
            master = parent,
            command = func,
            text = '',
            image = self.frames[0],
            corner_radius = STYLING['corner_radius'],
            fg_color = COLORS[color]['fg'],
            hover_color = COLORS[color]['hover'],
            text_color = COLORS[color]['text'],
        )

        self.grid(row = row, column = column, sticky = 'nsew', padx = STYLING['gap'], pady = STYLING['gap'])
        self.after(self.delay, self.animate)

    def animate(self):
        self.frame_index = (self.frame_index + 1) % len(self.frames)
        self.configure(image=self.frames[self.frame_index])
        self.after(self.delay, self.animate)

    def set_gif(self, gif_path, size=(60, 60)):
        self.frames = []
        img = Image.open(gif_path)

        for frame in ImageSequence.Iterator(img):
            frame = frame.convert('RGBA').resize(size, Image.LANCZOS)
            self.frames.append(ImageTk.PhotoImage(frame))

        self.frame_index = 0
        self.configure(image=self.frames[0])