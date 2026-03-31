import customtkinter as ctk

class Convertor:
    prefix={
        "kilo":1000,
        "hecto":100,
        "deca":10,
        "base":1,
        "deci":0.1,
        "centi":0.01,
        "milli":0.001,
        "micro":0.000001,
        "nano":0.000000001,
        "pico":0.000000000001,
        "femto":0.000000000000001,
        "atto":0.000000000000000001,
        "zepto":0.000000000000000000001,
        "yocto":0.000000000000000000000001
    }

    def __init__(self,value,pre, unit="unitati"):
        self.value=value
        self.pre= pre.lower()
        self.unit=unit

    def BaseUnit(self):
        factor=self.prefix.get(self.pre,1)
        return self.value*factor

    def ConvertTo(self,new_prefix):
        new_prefix=new_prefix.lower()
        if new_prefix not in self.prefix:
            return "invalid"

        base_value=self.BaseUnit()
        result= base_value/self.prefix[new_prefix]
        return result

# --- GUI Application ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Unit Converter")
        self.geometry("450x350")
        self.grid_columnconfigure(0, weight=1)

        # Title
        self.title_lbl = ctk.CTkLabel(self, text="Universal Prefix Converter", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_lbl.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Input Frame
        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)
        self.input_frame.grid_columnconfigure(1, weight=1)

        self.val_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Enter value (e.g. 100)")
        self.val_entry.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 10), sticky="ew")

        prefixes = list(Convertor.prefix.keys())
        
        # From Prefix
        self.from_combo = ctk.CTkComboBox(self.input_frame, values=prefixes)
        self.from_combo.set("kilo")
        self.from_combo.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="ew")

        # To Prefix
        self.to_combo = ctk.CTkComboBox(self.input_frame, values=prefixes)
        self.to_combo.set("milli")
        self.to_combo.grid(row=1, column=1, padx=10, pady=(0, 10), sticky="ew")

        # Convert Button
        self.convert_btn = ctk.CTkButton(self, text="Convert Now", command=self.perform_conversion, 
                                         height=40, font=ctk.CTkFont(size=14, weight="bold"))
        self.convert_btn.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        # Result display
        self.result_lbl = ctk.CTkLabel(self, text="-", font=ctk.CTkFont(size=20), text_color="#1f6aa5")
        self.result_lbl.grid(row=3, column=0, padx=20, pady=(10, 20))

    def perform_conversion(self):
        val_str = self.val_entry.get()
        if not val_str:
            self.result_lbl.configure(text="Please enter a value!", text_color="#d9534f")
            return
            
        try:
            val = float(val_str)
        except ValueError:
            self.result_lbl.configure(text="Enter a valid number!", text_color="#d9534f")
            return
            
        from_p = self.from_combo.get()
        to_p = self.to_combo.get()

        conv = Convertor(val, from_p)
        res = conv.ConvertTo(to_p)
        
        if res == "invalid":
            self.result_lbl.configure(text="Invalid prefix selected!", text_color="#d9534f")
        else:
            self.result_lbl.configure(text=f"{val:g} {from_p} = {res:g} {to_p}", text_color="#5cb85c")

if __name__ == "__main__":
    app = App()
    app.mainloop()