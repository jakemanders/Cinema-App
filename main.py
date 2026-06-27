from pathlib import Path
import sys
import tkinter as tk

# Ensure the src package is available when launching from the project root.
ROOT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT_DIR))

from src.gui import CinemaAppGUI


def main() -> None:
    root = tk.Tk()
    app = CinemaAppGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
