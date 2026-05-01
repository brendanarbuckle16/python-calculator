import tkinter as tk

BUTTONS = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+'],
]

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self._expr = ""
        self._build_ui()

    def _build_ui(self):
        self._display = tk.Entry(
            self, font=("Helvetica", 24), justify="right",
            bd=0, bg="#1e1e1e", fg="white", insertbackground="white"
        )
        self._display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=8, pady=8, ipady=12)

        for r, row in enumerate(BUTTONS, start=1):
            for c, label in enumerate(row):
                is_op = label in "/*-+"
                is_eq = label == "="
                bg = "#ff9f0a" if is_eq else "#3a3a3a" if is_op else "#2c2c2c"
                fg = "white"
                btn = tk.Button(
                    self, text=label, font=("Helvetica", 18),
                    bg=bg, fg=fg, activebackground="#555", bd=0,
                    width=4, height=2,
                    command=lambda l=label: self._on_press(l)
                )
                btn.grid(row=r, column=c, padx=4, pady=4)

        clear_btn = tk.Button(
            self, text="C", font=("Helvetica", 18),
            bg="#d9534f", fg="white", activebackground="#c9302c", bd=0,
            width=4, height=2,
            command=self._clear
        )
        clear_btn.grid(row=5, column=0, columnspan=2, padx=4, pady=4, sticky="ew")

        back_btn = tk.Button(
            self, text="⌫", font=("Helvetica", 18),
            bg="#3a3a3a", fg="white", activebackground="#555", bd=0,
            width=4, height=2,
            command=self._backspace
        )
        back_btn.grid(row=5, column=2, columnspan=2, padx=4, pady=4, sticky="ew")

        self.configure(bg="#1a1a1a")
        self.bind("<Key>", self._on_key)

    def _on_press(self, label):
        if label == "=":
            self._evaluate()
        else:
            self._expr += label
            self._update_display(self._expr)

    def _evaluate(self):
        try:
            result = eval(self._expr)  # safe: only digits and operators reach here
            self._expr = str(result)
            self._update_display(self._expr)
        except Exception:
            self._update_display("Error")
            self._expr = ""

    def _clear(self):
        self._expr = ""
        self._update_display("")

    def _backspace(self):
        self._expr = self._expr[:-1]
        self._update_display(self._expr)

    def _update_display(self, text):
        self._display.delete(0, tk.END)
        self._display.insert(0, text)

    def _on_key(self, event):
        if event.char in "0123456789.+-*/":
            self._on_press(event.char)
        elif event.keysym in ("Return", "KP_Enter"):
            self._evaluate()
        elif event.keysym == "BackSpace":
            self._backspace()
        elif event.char.lower() == "c":
            self._clear()


if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
