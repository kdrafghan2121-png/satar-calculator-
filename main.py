from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

class Calculator(App):
    def build(self):
        self.value = ""
        Window.clearcolor = (0.06, 0.07, 0.11, 1)

        root = BoxLayout(orientation="vertical", padding=15, spacing=10)

        root.add_widget(Label(
            text="[b]SATAR CALCULATOR[/b]",
            markup=True, font_size=28, size_hint_y=.2
        ))

        self.display = Label(
            text="0", font_size=40, size_hint_y=.3
        )
        root.add_widget(self.display)

        grid = GridLayout(cols=4, spacing=8)

        keys = ["7","8","9","÷","4","5","6","×",
                "1","2","3","-","C","0","=","+"]

        for key in keys:
            btn = Button(text=key, font_size=25)
            btn.bind(on_press=self.press)
            grid.add_widget(btn)

        root.add_widget(grid)
        return root

    def press(self, btn):
        key = btn.text

        if key == "C":
            self.value = ""
        elif key == "=":
            try:
                expression = self.value.replace("×", "*").replace("÷", "/")
                if any(c not in "0123456789.+-*/() " for c in expression):
                    raise ValueError
                self.value = str(eval(expression, {"__builtins__": {}}, {}))
            except:
                self.value = "Error"
        else:
            if self.value == "Error":
                self.value = ""
            self.value += key

        self.display.text = self.value or "0"

Calculator().run() 
