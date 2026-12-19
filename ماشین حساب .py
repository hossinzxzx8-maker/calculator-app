
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0.07, 0.07, 0.08, 1)

class Calculator(App):

    def build(self):

        main = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=10
        )

        self.display = Label(
            text="0",
            font_size=55,
            color=(1, 1, 1, 1),
            halign="right",
            valign="middle",
            size_hint=(1, 0.3)
        )

        main.add_widget(self.display)

        buttons = [
            ["C", "(", ")", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "DEL", "="]
        ]

        for row in buttons:

            line = BoxLayout(spacing=8)

            for item in row:

                color = (
                    (1, 0.55, 0.1, 1)
                    if item in ["/", "*", "-", "+", "="]
                    else (0.20, 0.20, 0.22, 1)
                )

                if item == "C":
                    color = (0.65, 0.18, 0.18, 1)

                btn = Button(
                    text=item,
                    font_size=27,
                    background_normal="",
                    background_color=color
                )

                btn.bind(on_press=self.click)
                line.add_widget(btn)

            main.add_widget(line)

        return main

    def click(self, instance):

        value = instance.text

        if value == "C":
            self.display.text = "0"

        elif value == "DEL":
            self.display.text = self.display.text[:-1] or "0"

        elif value == "=":
            try:
                expression = self.display.text
                allowed = "0123456789.+-*/() "
                if not all(c in allowed for c in expression):
                    raise ValueError

                result = eval(expression, {"__builtins__": {}}, {})
                self.display.text = str(result)

            except:
                self.display.text = "Error"

        else:
            if self.display.text == "0":
                self.display.text = value
            else:
                self.display.text += value


Calculator().run()
memory = 100

print(memory)
["C", "(", ")", "%"]