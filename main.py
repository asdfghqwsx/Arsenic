from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.properties import StringProperty

class Arsenic(MDApp):

    fahrenheit = StringProperty("--")
    kelvin = StringProperty("--")

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "BlueGray"
        return Builder.load_file("arsenic.kv")

    def convert(self):
        text = self.root.ids.celsius.text.strip()

        if text == "":
            self.fahrenheit = "--"
            self.kelvin = "--"
            return

        try:
            c = float(text)

            f = (c * 9 / 5) + 32
            k = c + 273.15

            self.fahrenheit = f"{f:.2f} °F"
            self.kelvin = f"{k:.2f} K"

        except:
            self.root.ids.celsius.text = ""
            self.fahrenheit = "Invalid"
            self.kelvin = "Invalid"

Arsenic().run()