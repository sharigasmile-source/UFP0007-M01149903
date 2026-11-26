# UFP0007 - Campus Device Monitor

A python console application that monitors campus devices-including **temperature sensors** , **printers** , and **lab computers** - and flags any hardware that needs attention.

## Features
- **Object-Oriented Design:** Uses a `Device` parent class with `TempSensor`, `Printer`, and `Computer` child classes demonstrating encapsulation, inheritance, and polymorphisim.
- **Persistent Storage:** Automatically loads and saves device records to `device_data.csv`.
- **Alert Filtering:** Identifies overheating sensors (> 35°C), low -toner printers       (< 15%>), and over loaded computers (> 90% CPU).
- **Input Validation:** Handles invalid user entries without crashing.

## Project Structure
- `devices.py` -- Parent and child class definitions.
- `main.py` -- Menu loop, file handling , and user interaction functions.
- `TEST_PLAN.md` -- Test cases, expected/actual results, and bug fixes.

## How to Run
1. Ensure Python 3 is installed
2. Open a terminal in the project directory and run:
   ```bash
   python main.py
   ```

