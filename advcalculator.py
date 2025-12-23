import tkinter as tk
from tkinter import messagebox

# ---------- Dark Mode Colors ----------
BG = "#1e1e1e"
FG = "#ffffff"
BTN = "#333333"
ENTRY_BG = "#2b2b2b"


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Calculator")
        self.root.geometry("420x550")
        self.root.configure(bg=BG)

        self.create_widgets()

    # ---------- UI ----------
    def create_widgets(self):
        tk.Label(self.root, text="Advanced Calculator",
                 font=("Arial", 16, "bold"),
                 bg=BG, fg=FG).pack(pady=10)

        self.num1_entry = tk.Entry(self.root, font=("Arial", 14),
                                  bg=ENTRY_BG, fg=FG, insertbackground=FG)
        self.num1_entry.pack(pady=5)

        self.num2_entry = tk.Entry(self.root, font=("Arial", 14),
                                  bg=ENTRY_BG, fg=FG, insertbackground=FG)
        self.num2_entry.pack(pady=5)

        buttons = [
            ("Add", self.add),
            ("Subtract", self.subtract),
            ("Multiply", self.multiply),
            ("Divide", self.divide),
            ("Modulus", self.modulus),
            ("Power", self.power),
            ("Percentage", self.percentage)
        ]

        for text, cmd in buttons:
            tk.Button(self.root, text=text, width=18,
                      bg=BTN, fg=FG, command=cmd).pack(pady=3)

        self.result_label = tk.Label(self.root, text="Result: ",
                                     font=("Arial", 14),
                                     bg=BG, fg=FG)
        self.result_label.pack(pady=10)

        tk.Label(self.root, text="Calculation History",
                 font=("Arial", 12, "bold"),
                 bg=BG, fg=FG).pack()

        self.history_list = tk.Listbox(self.root, width=50, height=10,
                                       bg=ENTRY_BG, fg=FG)
        self.history_list.pack(pady=5)

    # ---------- Utility ----------
    def get_numbers(self):
        try:
            n1 = float(self.num1_entry.get())
            n2 = float(self.num2_entry.get())
            return n1, n2
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers")
            return None, None

    def save_to_file(self, text):
        with open("history.txt", "a") as file:
            file.write(text + "\n")

    def show_result(self, text):
        self.result_label.config(text="Result: " + text)
        self.history_list.insert(tk.END, text)
        self.save_to_file(text)

    # ---------- Operations ----------
    def add(self):
        n1, n2 = self.get_numbers()
        if n1 is not None:
            self.show_result(f"{n1} + {n2} = {n1 + n2}")

    def subtract(self):
        n1, n2 = self.get_numbers()
        if n1 is not None:
            self.show_result(f"{n1} - {n2} = {n1 - n2}")

    def multiply(self):
        n1, n2 = self.get_numbers()
        if n1 is not None:
            self.show_result(f"{n1} × {n2} = {n1 * n2}")

    def divide(self):
        n1, n2 = self.get_numbers()
        if n1 is not None:
            try:
                self.show_result(f"{n1} ÷ {n2} = {n1 / n2}")
            except ZeroDivisionError:
                messagebox.showerror("Error", "Division by zero not allowed")

    def modulus(self):
        n1, n2 = self.get_numbers()
        if n1 is not None:
            self.show_result(f"{n1} % {n2} = {n1 % n2}")

    def power(self):
        n1, n2 = self.get_numbers()
        if n1 is not None:
            self.show_result(f"{n1} ^ {n2} = {n1 ** n2}")

    def percentage(self):
        n1, n2 = self.get_numbers()
        if n1 is not None:
            try:
                self.show_result(f"{n1} of {n2} = {(n1 / n2) * 100}%")
            except ZeroDivisionError:
                messagebox.showerror("Error", "Percentage not possible")


# ---------- Run Application ----------
if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()
