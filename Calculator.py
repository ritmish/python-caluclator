import ast
import operator
import tkinter as tk
from tkinter import messagebox

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

def calculate(expression):
    """Evaluate a calculator expression containing only safe math operations."""
    tree = ast.parse(expression, mode="eval")
    return evaluate_node(tree.body)

def evaluate_node(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](evaluate_node(node.operand))

    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left = evaluate_node(node.left)
        right = evaluate_node(node.right)
        return OPERATORS[type(node.op)](left, right)

    raise ValueError("Only numbers and basic math operators are supported")

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Python Calculator")
        self.geometry("360x500")
        self.minsize(320, 440)
        self.configure(bg="#17202a")

        self.expression = tk.StringVar()
        self.display = tk.Entry(
            self,
            textvariable=self.expression,
            font=("Segoe UI", 24),
            justify="right",
            relief="flat",
            bd=0,
            bg="#243447",
            fg="white",
            insertbackground="white",
        )
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=14, pady=14, ipady=16)

        buttons = [
            ("C", 1, 0, "clear"), ("⌫", 1, 1, "backspace"), ("(", 1, 2, "input"), (")", 1, 3, "input"),
            ("7", 2, 0, "input"), ("8", 2, 1, "input"), ("9", 2, 2, "input"), ("/", 2, 3, "input"),
            ("4", 3, 0, "input"), ("5", 3, 1, "input"), ("6", 3, 2, "input"), ("*", 3, 3, "input"),
            ("1", 4, 0, "input"), ("2", 4, 1, "input"), ("3", 4, 2, "input"), ("-", 4, 3, "input"),
            ("0", 5, 0, "input"), (".", 5, 1, "input"), ("=", 5, 2, "equals"), ("+", 5, 3, "input"),
        ]

        for label, row, column, action in buttons:
            button = tk.Button(
                self,
                text=label,
                command=lambda value=label, selected_action=action: self.press(value, selected_action),
                font=("Segoe UI", 16, "bold"),
                relief="flat",
                bd=0,
                bg="#34495e" if action == "input" else "#e67e22",
                fg="white",
                activebackground="#5d6d7e",
                activeforeground="white",
            )
            button.grid(row=row, column=column, sticky="nsew", padx=5, pady=5)

        for row in range(1, 6):
            self.grid_rowconfigure(row, weight=1)
        for column in range(4):
            self.grid_columnconfigure(column, weight=1)

        self.bind("<Return>", lambda event: self.press("=", "equals"))
        self.bind("<Escape>", lambda event: self.press("C", "clear"))
        self.display.focus_set()

    def press(self, value, action):
        if action == "clear":
            self.expression.set("")
        elif action == "backspace":
            self.expression.set(self.expression.get()[:-1])
        elif action == "equals":
            self.solve()
        else:
            self.expression.set(self.expression.get() + value)

    def solve(self):
        try:
            result = calculate(self.expression.get())
            self.expression.set(str(result))
        except (SyntaxError, ValueError, ZeroDivisionError, OverflowError):
            messagebox.showerror("Invalid calculation", "Please enter a valid math expression.")
            self.expression.set("")

if __name__ == "__main__":
    Calculator().mainloop()