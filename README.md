# Python Calculator with GUI

A modern, user-friendly calculator application built with Python and tkinter.

## Features

- **Basic Operations**: Addition, subtraction, multiplication, division
- **Advanced Functions**:
  - Percentage calculations
  - Sign toggle (positive/negative)
  - Decimal support
  - Backspace/delete functionality
- **Modern UI**: Dark theme with color-coded buttons
- **Keyboard Support**: Use your keyboard for faster input
- **Error Handling**: Prevents division by zero and handles invalid operations

## Requirements

- Python 3.x
- tkinter (usually comes pre-installed with Python)

## Installation

1. Clone or download this repository
2. Ensure Python 3 is installed on your system

## Usage

Run the calculator using:

```bash
python calculator.py
```

Or on some systems:

```bash
python3 calculator.py
```

## How to Use

### Mouse Controls

- Click number buttons (0-9) to enter numbers
- Click operator buttons (+, -, ×, ÷) to perform operations
- Click **=** to calculate result
- Click **C** to clear everything
- Click **⌫** to delete last digit
- Click **%** to convert to percentage
- Click **±** to toggle positive/negative

### Keyboard Shortcuts

- **Numbers**: 0-9 or numpad 0-9
- **Operators**: +, -, *, / (or numpad operators)
- **Decimal**: . or numpad decimal
- **Calculate**: Enter or numpad Enter
- **Clear**: Escape
- **Backspace**: Backspace key
- **Percentage**: %

## Examples

1. **Simple calculation**: `5 + 3 = 8`
2. **Decimal calculation**: `10.5 × 2 = 21`
3. **Percentage**: Enter `50` then click `%` → `0.5`
4. **Sign toggle**: Enter `25` then click `±` → `-25`

## UI Layout

```
┌─────────────────────────┐
│   Previous Operation    │
│                         │
│        Display          │
├────┬────┬────┬──────────┤
│ C  │ ⌫  │ %  │    /     │
├────┼────┼────┼──────────┤
│ 7  │ 8  │ 9  │    ×     │
├────┼────┼────┼──────────┤
│ 4  │ 5  │ 6  │    -     │
├────┼────┼────┼──────────┤
│ 1  │ 2  │ 3  │    +     │
├────┼────┼────┼──────────┤
│ ±  │ 0  │ .  │    =     │
└────┴────┴────┴──────────┘
```

## Color Scheme

- **Background**: Dark (#1e1e1e)
- **Number Buttons**: Dark gray (#333333)
- **Operator Buttons**: Orange (#ff9500)
- **Special Buttons**: Medium gray (#505050)
- **Text**: White (#ffffff)

## License

Free to use and modify.

## Author

Created with Python and tkinter.
