import customtkinter as ctk
import darkdetect
from gif_animation import GIFAnimation
from PIL import Image

from settings import *
from buttons import *
from gif_animation import GIFAnimation

try: from ctypes import windll, byref, sizeof, c_int
except:
    pass


class Calculator(ctk.CTk):
    def __init__(self, is_dark):
        
        # setup
        super().__init__(fg_color = (WHITE, BLACK))
        ctk.set_appearance_mode(f'{"dark" if is_dark else "light"}')
       
        self.geometry (f"{APP_SIZE[0]}x{APP_SIZE[1]}")
        self.resizable(False, False)
        self.title('')
        self.iconbitmap('empty.ico')
        self.change_title_bar_color(is_dark)

        # layout
        self.rowconfigure(list(range(MAIN_ROWS)), weight=1, uniform = 'a')
        self.columnconfigure(list(range(MAIN_COLUMNS)), weight=1, uniform = 'a')

        # data
        self.result_string = ctk.StringVar(value = '0')
        self.formula_string = ctk.StringVar(value = '0')

        # widget
        self.create_widgets()
        self.display_nums = []
        self.full_operation = []

        self.mainloop()

    def create_widgets(self):
        # font
        main_font = ctk.CTkFont(family = FONT, size = NORMAL_FONT_SIZE)
        result_font = ctk.CTkFont(family = FONT, size = OUTPUT_FONT_SIZE)
        
        OutputLabel(self, 0, 'SE', main_font, self.formula_string) # formula
        OutputLabel(self, 1, 'E', result_font, self.result_string)  # output

        # AC button
        Button(
            parent = self, 
            func = self.clear,
            text = OPERATORS['clear']['text'],
            row = OPERATORS['clear']['row'],
            column = OPERATORS['clear']['col'], 
            font = main_font,
        )
        # % button
        Button(
            parent = self, 
            func = self.percent,
            text = OPERATORS['percent']['text'],
            row = OPERATORS['percent']['row'],
            column = OPERATORS['percent']['col'], 
            font = main_font,
        )

        # invert button
        invert_image = ctk.CTkImage(
            light_image = Image.open(OPERATORS['invert']['image path']['dark']),
            dark_image = Image.open(OPERATORS['invert']['image path']['light']),
            size = (60, 60)
        )

        ImageButton(
            parent = self,
            func = self.invert,
            row = OPERATORS['invert']['row'],
            column = OPERATORS['invert']['col'],
            image = invert_image,
            color = 'dark_gray'
        )

        # math buttons
        for operator, data in MATH_POSITIONS.items():
            MathButton(
                parent = self,
                text = data['character'],
                operator = operator,
                func = self.math_press,
                row = data['row'],
                column = data['col'],
                font = main_font,
            )

        # number buttons
        for num, data in NUM_POSITIONS.items():
            NumButton(
                parent = self,
                text = num,
                func = self.number_press,
                row = data['row'],
                column = data['col'],
                font = main_font,
                color = 'light_gray'
            )

        # toggle light/dark mode buttons
        toggle = ctk.CTkImage(
            dark_image = Image.open(GIF['Vivi']['image_path']),
            light_image = Image.open(GIF['Rotta']['image_path']),  
            size = (100, 100)      
        )

        self.gif_animation = GIFAnimation(
            parent = self,
            row = GIF['Vivi']['row'],
            column = GIF['Vivi']['col'],
            gif_path = GIF['Vivi']['image_path'],
            func = self.toggle_theme,
            size = (100, 100),
            color = 'dark_gray'
        )

    def number_press(self, value):
        self.display_nums.append(str(value))
        full_number = ''.join(self.display_nums)
        self.result_string.set(full_number)

    def math_press(self, value):
        current_number = ''.join(self.display_nums)

        if current_number:
            self.full_operation.append(current_number)

            if value != '=':
                # update data
                self.full_operation.append(value)
                self.display_nums.clear()
                # update output
                self.result_string.set('')
                self.formula_string.set(' '.join(self.full_operation))

            else:
                formula = ' '.join(self.full_operation)
                result = eval(formula)

                # format result
                if isinstance(result, float):
                    if result.is_integer():
                        result = int(result)
                    else:
                        result = round(result, 6)

                # update data
                self.full_operation.clear()
                self.display_nums = [str(result)]
                # update output
                self.result_string.set(result)
                self.formula_string.set(formula)

    def clear(self):
        # clear the output
        self.result_string.set('0')
        self.formula_string.set('')

        # clear the data
        self.display_nums.clear()
        self.full_operation.clear()
    
    def percent(self):
        if self.display_nums:

            current_number = float (''.join(self.display_nums))
            percent_number = current_number / 100

            self.display_nums = list(str(percent_number))
            self.result_string.set(''.join(self.display_nums))

    def invert(self):
        current_number = ''.join(self.display_nums)

        if current_number:
            if float(current_number) > 0:
                self.display_nums.insert(0, '-')
            else:
                del self.display_nums[0]

            self.result_string.set(''.join(self.display_nums))

    def toggle_theme(self):
        mode = ctk.get_appearance_mode().lower()

        if mode == 'dark':
            ctk.set_appearance_mode("light")
            self.change_title_bar_color(False)
            self.gif_animation.set_gif(GIF['Rotta']['image_path'], size = (100, 100))
        else:
            ctk.set_appearance_mode("dark")
            self.change_title_bar_color(True)
            self.gif_animation.set_gif(GIF['Vivi']['image_path'], size = (100, 100))
            
    def change_title_bar_color(self, is_dark):
        try:
            HWND = windll.user32.GetParent(self.winfo_id()) 
            WDMW_ATTRIBUTE = 35
            COLOR = TITLE_BAR_HEX_COLOR['dark'] if is_dark else TITLE_BAR_HEX_COLOR['light']
            windll.dwmapi.DwmSetWindowAttribute(HWND, WDMW_ATTRIBUTE, byref(c_int(COLOR)), sizeof(c_int))
        except:
            pass

            
class OutputLabel(ctk.CTkLabel):
    def __init__(self, pafrent, row, anchor, font, string_var):
        super().__init__(master = pafrent, textvariable = string_var, font = font)
        self.grid(column = 0, columnspan = 4, row = row, sticky = anchor, padx = 10, pady = 10)




if __name__ == "__main__":
    Calculator(darkdetect.isDark())
