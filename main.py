# main.py

import tkinter as tk

from gui import HangmanGUI
from database import create_database


def main():

    create_database()

    root = tk.Tk()

    app = HangmanGUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()