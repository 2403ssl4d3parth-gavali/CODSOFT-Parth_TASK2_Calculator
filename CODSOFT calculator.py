from tkinter import *
import math

class AdvancedCalc:

    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Calculator")
        self.root.geometry("420x600")
        self.root.configure(bg="#FCC602")

        self.expression = ""
        self.input_text = StringVar()

        self.create_display()
        self.create_buttons()

    def create_display(self):
        self.display_frame = Frame(self.root, bg="#906C08")
        self.display_frame.pack(expand=True, fill="both")

        self.display = Entry(
            self.display_frame,
            textvariable=self.input_text,
            font=("Consolas", 24),
            bd=10,
            relief=RIDGE,
            justify="right",
            bg="#FADF5A"
        )
        self.display.pack(fill="both", padx=10, pady=20, ipady=20)

    def create_buttons(self):
        self.button_frame = Frame(self.root, bg="#B78831")
        self.button_frame.pack(expand=True, fill="both")

        buttons = [
            ('C',1,0), ('⌫',1,1), ('%',1,2), ('/',1,3),
            ('7',2,0), ('8',2,1), ('9',2,2), ('*',2,3),
            ('4',3,0), ('5',3,1), ('6',3,2), ('-',3,3),
            ('1',4,0), ('2',4,1), ('3',4,2), ('+',4,3),
            ('±',5,0), ('0',5,1), ('.',5,2), ('=',5,3),
            ('√',6,0), ('x²',6,1), ('x³',6,2), ('^',6,3)
        ]

        for (text,row,col) in buttons:
            self.create_button(text, row, col)

        for i in range(7):
            self.button_frame.rowconfigure(i, weight=1)
        for j in range(4):
            self.button_frame.columnconfigure(j, weight=1)

    def create_button(self, text, row, col):
        Button(
            self.button_frame,
            text=text,
            font=("Poly", 16, "bold"),
            bd=2,
            relief=RIDGE,
            bg="#E48A22",
            fg="white",
            command=lambda: self.button_action(text)
        ).grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

    def button_action(self, value):
        if value == "C":
            self.clear_all()
        elif value == "⌫":
            self.backspace()
        elif value == "=":
            self.calculate()
        elif value == "√":
            self.square_root()
        elif value == "x²":
            self.square()
        elif value == "x³":
            self.cube()
        elif value == "±":
            self.change_sign()
        elif value == "^":
            self.add_power()
        else:
            self.append_value(value)

    def append_value(self, value):
        self.expression += str(value)
        self.input_text.set(self.expression)

    def clear_all(self):
        self.expression = ""
        self.input_text.set("")

    def backspace(self):
        self.expression = self.expression[:-1]
        self.input_text.set(self.expression)

    def calculate(self):
        try:
            result = eval(self.expression)
            self.expression = str(result)
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def square_root(self):
        try:
            result = math.sqrt(float(self.expression))
            self.expression = str(result)
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def square(self):
        try:
            result = float(self.expression) ** 2
            self.expression = str(result)
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def cube(self):
        try:
            result = float(self.expression) ** 3
            self.expression = str(result)
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def change_sign(self):
        try:
            result = -1 * float(self.expression)
            self.expression = str(result)
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def add_power(self):
        self.expression += "**"
        self.input_text.set(self.expression)


if __name__ == "__main__":
    root = Tk()
    app = AdvancedCalc(root)
    root.mainloop()