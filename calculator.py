import tkinter as tk

class SimpleCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator - CodSoft Task")
        self.root.geometry("350x400")
        self.root.resizable(False, False)

        self.create_ui()

    def create_ui(self):
        self.display = tk.Entry(self.root, font=("Segoe UI", 18), justify="right")
        self.display.pack(fill="x", padx=10, pady=10)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack()

        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("0", 3, 0), (".", 3, 1), ("C", 3, 2), ("+", 3, 3),
            ("=", 4, 0, 4)
        ]

        for btn in buttons:
            text = btn[0]
            row = btn[1]
            col = btn[2]
            colspan = btn[3] if len(btn) == 4 else 1

            tk.Button(
                btn_frame,
                text=text,
                width=6,
                height=2,
                font=("Segoe UI", 12),
                command=lambda t=text: self.on_click(t)
            ).grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=3, pady=3)

    def on_click(self, char):
        if char == "C":
            self.display.delete(0, tk.END)
        elif char == "=":
            try:
                result = eval(self.display.get())
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, str(result))
            except:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
        else:
            self.display.insert(tk.END, char)


if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleCalculator(root)
    root.mainloop()
