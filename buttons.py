from tkinter import ttk
from customtkinter import CTkButton
from gif_animation import GIFAnimation


from settings import *

class Button(CTkButton):
    def __init__(self, parent, row, column, text, func, font, color = 'dark_gray'):
        super().__init__(
            master = parent, 
            text = text, 
            command = func,
            corner_radius = STYLING['corner_radius'],
            font = font,
            fg_color = COLORS[color]['fg'],
            hover_color = COLORS[color]['hover'],
            text_color = COLORS[color]['text'],
        )
        
        self.grid(row = row, column = column, sticky = 'nsew', padx = STYLING['gap'], pady = STYLING['gap'])

class MathButton(Button):
    def __init__(self, parent, text, operator, func, row, column, font, color = 'orange'):
        super().__init__(
            parent = parent,
            row = row,
            column = column,
            text = text,
            func = lambda: func(operator),
            font = font,
            color = color,
        )

class NumButton(Button):
    def __init__(self, parent, text, func, row, column, font, color = 'light_gray'):
        super().__init__(
            parent = parent,
            row = row,
            column = column,
            text = text,
            func = lambda: func(text),
            font = font,
            color = color
        )

class ImageButton(CTkButton):
    def __init__(self, parent, row,  column, image, func, text = '', color = 'dark_gray'):
        super().__init__(
            master = parent, 
            command = func,
            text = text,
            image = image,
            corner_radius = STYLING['corner_radius'],
            fg_color = COLORS[color]['fg'],
            hover_color = COLORS[color]['hover'],
            text_color = COLORS[color]['text'],
        )
        
        self.grid(row = row, column = column, sticky = 'nsew', padx= STYLING['gap'], pady= STYLING['gap'])

class ToggleButton(CTkButton):
    def __init__(self, parent, row, column, image, func, text = '', color = 'dark_gray'):
        super().__init__(
            master = parent, 
            command = func,
            text = '',
            image = image,
            corner_radius = STYLING['corner_radius'],
            fg_color = COLORS[color]['fg'],
            hover_color = COLORS[color]['hover'],
            text_color = COLORS[color]['text'],
        )
        
        self.grid(row = row, column = column, sticky = 'nsew', padx= STYLING['gap'], pady= STYLING['gap'])