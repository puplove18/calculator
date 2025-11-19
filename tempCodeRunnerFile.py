import customtkinter as ctk
import darkdetect

from settings import *
from buttons import Button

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


    def clear(self):
        print ('clear')
    
    def percent(self):
        print ('percent')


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
