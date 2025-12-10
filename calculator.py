#!/usr/bin/env python3
"""
Simple Calculator with GUI
A modern calculator application using tkinter
"""

import tkinter as tk
from tkinter import font
import math


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        # Calculator state
        self.current_value = ""
        self.previous_value = ""
        self.operation = None
        self.new_number = True

        # Create UI
        self.create_display()
        self.create_buttons()

        # Keyboard bindings
        self.bind_keyboard()

    def create_display(self):
        """Create the display area"""
        display_frame = tk.Frame(self.root, bg="#1e1e1e")
        display_frame.pack(pady=20, padx=20, fill=tk.BOTH)

        # Previous operation display
        self.prev_display = tk.Label(
            display_frame,
            text="",
            font=("Segoe UI", 14),
            bg="#1e1e1e",
            fg="#888888",
            anchor="e",
            height=1
        )
        self.prev_display.pack(fill=tk.BOTH)

        # Main display
        self.display = tk.Label(
            display_frame,
            text="0",
            font=("Segoe UI", 36, "bold"),
            bg="#1e1e1e",
            fg="#ffffff",
            anchor="e",
            padx=10,
            height=2
        )
        self.display.pack(fill=tk.BOTH)

    def create_buttons(self):
        """Create calculator buttons"""
        button_frame = tk.Frame(self.root, bg="#1e1e1e")
        button_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        # Button layout
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]

        # Button colors
        operator_color = "#ff9500"
        number_color = "#333333"
        special_color = "#505050"
        equals_color = "#ff9500"

        for row_idx, row in enumerate(buttons):
            for col_idx, button_text in enumerate(row):
                # Determine button color
                if button_text in ['/', '×', '-', '+', '=']:
                    bg_color = operator_color
                    fg_color = "#ffffff"
                elif button_text in ['C', '⌫', '%', '±']:
                    bg_color = special_color
                    fg_color = "#ffffff"
                else:
                    bg_color = number_color
                    fg_color = "#ffffff"

                button = tk.Button(
                    button_frame,
                    text=button_text,
                    font=("Segoe UI", 20, "bold"),
                    bg=bg_color,
                    fg=fg_color,
                    activebackground=bg_color,
                    activeforeground="#ffffff",
                    border=0,
                    cursor="hand2",
                    command=lambda x=button_text: self.button_click(x)
                )

                button.grid(
                    row=row_idx,
                    column=col_idx,
                    sticky="nsew",
                    padx=5,
                    pady=5
                )

        # Configure grid weights for responsive design
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.grid_columnconfigure(i, weight=1)

    def button_click(self, value):
        """Handle button clicks"""
        if value.isdigit() or value == '.':
            self.number_input(value)
        elif value in ['/', '×', '-', '+']:
            self.operator_input(value)
        elif value == '=':
            self.equals()
        elif value == 'C':
            self.clear()
        elif value == '⌫':
            self.backspace()
        elif value == '%':
            self.percentage()
        elif value == '±':
            self.toggle_sign()

    def number_input(self, num):
        """Handle number input"""
        if self.new_number:
            self.current_value = num if num != '.' else '0.'
            self.new_number = False
        else:
            if num == '.' and '.' in self.current_value:
                return
            self.current_value += num

        self.update_display()

    def operator_input(self, op):
        """Handle operator input"""
        if self.current_value:
            if self.operation and not self.new_number:
                self.equals()

            self.previous_value = self.current_value
            self.operation = op
            self.new_number = True

            # Update previous display
            op_symbol = op
            self.prev_display.config(text=f"{self.previous_value} {op_symbol}")

    def equals(self):
        """Calculate result"""
        if not self.operation or not self.previous_value:
            return

        try:
            prev = float(self.previous_value)
            curr = float(self.current_value) if self.current_value else 0

            if self.operation == '+':
                result = prev + curr
            elif self.operation == '-':
                result = prev - curr
            elif self.operation == '×':
                result = prev * curr
            elif self.operation == '/':
                if curr == 0:
                    self.display.config(text="Error: Div by 0")
                    self.current_value = ""
                    self.previous_value = ""
                    self.operation = None
                    return
                result = prev / curr

            # Format result
            if result == int(result):
                self.current_value = str(int(result))
            else:
                self.current_value = str(round(result, 10))
                # Remove trailing zeros
                if '.' in self.current_value:
                    self.current_value = self.current_value.rstrip('0').rstrip('.')

            self.prev_display.config(text="")
            self.previous_value = ""
            self.operation = None
            self.new_number = True
            self.update_display()

        except Exception as e:
            self.display.config(text="Error")
            self.current_value = ""

    def clear(self):
        """Clear calculator"""
        self.current_value = ""
        self.previous_value = ""
        self.operation = None
        self.new_number = True
        self.display.config(text="0")
        self.prev_display.config(text="")

    def backspace(self):
        """Remove last digit"""
        if self.current_value and not self.new_number:
            self.current_value = self.current_value[:-1]
            if not self.current_value:
                self.current_value = "0"
                self.new_number = True
            self.update_display()

    def percentage(self):
        """Convert to percentage"""
        if self.current_value:
            try:
                value = float(self.current_value) / 100
                self.current_value = str(value)
                self.update_display()
            except:
                pass

    def toggle_sign(self):
        """Toggle positive/negative"""
        if self.current_value and self.current_value != "0":
            if self.current_value.startswith('-'):
                self.current_value = self.current_value[1:]
            else:
                self.current_value = '-' + self.current_value
            self.update_display()

    def update_display(self):
        """Update display with current value"""
        display_text = self.current_value if self.current_value else "0"

        # Limit display length
        if len(display_text) > 12:
            try:
                num = float(display_text)
                display_text = f"{num:.6e}"
            except:
                display_text = display_text[:12]

        self.display.config(text=display_text)

    def bind_keyboard(self):
        """Bind keyboard shortcuts"""
        self.root.bind('<Return>', lambda e: self.equals())
        self.root.bind('<KP_Enter>', lambda e: self.equals())
        self.root.bind('<Escape>', lambda e: self.clear())
        self.root.bind('<BackSpace>', lambda e: self.backspace())

        # Number keys
        for i in range(10):
            self.root.bind(str(i), lambda e, num=str(i): self.number_input(num))
            self.root.bind(f'<KP_{i}>', lambda e, num=str(i): self.number_input(num))

        # Operator keys
        self.root.bind('+', lambda e: self.operator_input('+'))
        self.root.bind('<KP_Add>', lambda e: self.operator_input('+'))
        self.root.bind('-', lambda e: self.operator_input('-'))
        self.root.bind('<KP_Subtract>', lambda e: self.operator_input('-'))
        self.root.bind('*', lambda e: self.operator_input('×'))
        self.root.bind('<KP_Multiply>', lambda e: self.operator_input('×'))
        self.root.bind('/', lambda e: self.operator_input('/'))
        self.root.bind('<KP_Divide>', lambda e: self.operator_input('/'))
        self.root.bind('.', lambda e: self.number_input('.'))
        self.root.bind('<KP_Decimal>', lambda e: self.number_input('.'))
        self.root.bind('%', lambda e: self.percentage())


def main():
    """Main function to run the calculator"""
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
