from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
import math, re

Window.clearcolor = (0.02, 0.05, 0.02, 1)
GREEN = (0.13, 0.9, 0.3, 1)
DARK = (0.05, 0.1, 0.05, 1)

class Calc(BoxLayout):
    def __init__(self, **kw):
        super().__init__(orientation="vertical", padding=10, spacing=6, **kw)
        self.expr = ""
        self.inv = False
        self.deg = True
        self.add_widget(Label(text="SCIENTIFIC CALCULATOR", color=GREEN,
                              font_size=20, size_hint_y=0.07))
        self.disp = Label(text="0", font_size=44, halign="left", size_hint_y=0.12)
        self.disp.bind(size=self.disp.setter("text_size"))
        self.add_widget(self.disp)
        self.res = Label(text="= 0", font_size=40, bold=True, color=GREEN,
                         halign="left", size_hint_y=0.12)
        self.res.bind(size=self.res.setter("text_size"))
        self.add_widget(self.res)
        self.sci = GridLayout(cols=5, spacing=4, size_hint_y=0.34)
        self.add_widget(self.sci)
        self.build_sci()
        grid = GridLayout(cols=4, spacing=4, size_hint_y=0.35)
        keys = ["C", "<x", "%", "/",
                "7", "8", "9", "x",
                "4", "5", "6", "-",
                "1", "2", "3", "+",
                "+/-", "0", ".", "="]
        for k in keys:
            if k in ["/", "x", "-", "+"]:
                bg, fg = (0.05, 0.25, 0.08, 1), GREEN
            elif k == "=":
                bg, fg = (0.13, 0.9, 0.3, 1), (0, 0, 0, 1)
            elif k in ["C", "<x", "%"]:
                bg, fg = DARK, GREEN
            else:
                bg, fg = DARK, (1, 1, 1, 1)
            b = Button(text=k, font_size=28, background_color=bg, color=fg)
            b.bind(on_press=lambda btn, k=k: self.press(k))
            grid.add_widget(b)
        self.add_widget(grid)

    def build_sci(self):
        self.sci.clear_widgets()
        if self.inv:
            rows = ["asin", "acos", "atan", "pi", "e",
                    "e^x", "10^x", "sqrt", "x^(1/y)", "cbrt",
                    "x!", "1/x", "|x|", "()", "x^3",
                    "Inv", "exp", "log", "ln", "DEG" if self.deg else "RAD"]
        else:
            rows = ["sin", "cos", "tan", "pi", "e",
                    "ln", "log", "x^2", "x^y", "sqrt",
                    "x!", "1/x", "|x|", "()", "x^3",
                    "Inv", "exp", "10^x", "cbrt", "DEG" if self.deg else "RAD"]
        for k in rows:
            fg = GREEN if k in ["Inv", "DEG", "RAD"] else (1, 1, 1, 1)
            b = Button(text=k, font_size=19, background_color=DARK, color=fg)
            b.bind(on_press=lambda btn, k=k: self.press(k))
            self.sci.add_widget(b)

    def show(self):
        self.disp.text = self.expr if self.expr else "0"

    def evaluate(self, s):
        s = s.replace("x", "*").replace("pi", "math.pi")
        s = re.sub(r"(\d+(?:\.\d+)?|\))!", r"math.factorial(int(\1))", s)
        s = s.replace("^", "**")
        funcs = {}
        for name in ["sin", "cos", "tan"]:
            f = getattr(math, name)
            funcs[name] = (lambda f: lambda v: f(math.radians(v) if self.deg else v))(f)
        for name in ["asin", "acos", "atan"]:
            f = getattr(math, name)
            funcs[name] = (lambda f: lambda v: math.degrees(f(v)) if self.deg else f(v))(f)
        funcs.update({
            "ln": math.log, "log": math.log10, "exp": math.exp,
            "sqrt": math.sqrt, "cbrt": lambda v: v ** (1/3),
            "abs": abs, "e": math.e, "math": math,
        })
        return eval(s, {"__builtins__": {}}, funcs)

    def press(self, k):
        if k == "Inv":
            self.inv = not self.inv
            self.build_sci()
            return
        if k in ["DEG", "RAD"]:
            self.deg = not self.deg
            self.build_sci()
            return
        if k == "C":
            self.expr = ""
            self.res.text = "= 0"
        elif k == "<x":
            self.expr = self.expr[:-1]
        elif k == "=":
            try:
                r = self.evaluate(self.expr)
                self.res.text = "= " + str(round(r, 10))
                self.expr = str(round(r, 10))
            except Exception:
                self.res.text = "= Error"
        elif k == "+/-":
            self.expr = "-(" + self.expr + ")" if self.expr else "-"
        elif k == "%":
            self.expr += "/100"
        elif k == "()":
            self.expr += "(" if self.expr.count("(") <= self.expr.count(")") else ")"
        elif k == "x^2":
            self.expr += "^2"
        elif k == "x^3":
            self.expr += "^3"
        elif k == "x^y":
            self.expr += "^"
        elif k == "x^(1/y)":
            self.expr += "^(1/"
        elif k == "e^x":
            self.expr += "exp("
        elif k == "10^x":
            self.expr += "10^("
        elif k == "1/x":
            self.expr += "1/("
        elif k == "|x|":
            self.expr += "abs("
        elif k == "x!":
            self.expr += "!"
        elif k in ["sin", "cos", "tan", "asin", "acos", "atan",
                   "ln", "log", "exp", "sqrt", "cbrt"]:
            self.expr += k + "("
        else:
            self.expr += k
        self.show()

class KatadaCalculator(App):
    title = "KATADA CALCULATOR"
    def build(self):
        return Calc()

if __name__ == "__main__":
    KatadaCalculator().run()