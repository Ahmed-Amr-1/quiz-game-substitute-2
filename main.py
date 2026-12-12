"""
main.py
Team 5 - Ahmed, Khairy, Hamza
Zewail City - CSAI101 Final Project

This is the main launcher file.
It allows the user to choose between:
  1. CLI Mode (Command Line Interface) - prints to terminal
  2. GUI Mode (Graphical User Interface) - tkinter windows

The program input is read from file(s) as required.
The program output is printed to screen AND saved to file(s) as required.
"""

import sys


def show_menu():
    """
    Displays the main menu to the user.
    Returns the chosen mode.
    """
    print("=" * 60)
    print("     مسابقة زويل الممتعة - الفريق 5")
    print("     Ahmed, Khairy, Hamza")
    print("=" * 60)
    print()
    print("اختر وضع التشغيل:")
    print("  1. 🖥️  CLI Mode (سطر الأوامر) - يطبع على الشاشة السودا")
    print("  2. 🪟 GUI Mode (واجهة رسومية) - نوافذ تفاعلية")
    print()


def main():
    """
    Main entry point for the quiz game.
    Handles mode selection and launches the appropriate module.
    """
    show_menu()

    while True:
        choice = input("اختار رقم (1-2): ").strip()

        if choice == "1":
            print()
            print("[INFO] Launching CLI Mode...")
            print()
            # Import and run CLI mode
            from cli_mode import main_cli
            main_cli()
            break

        elif choice == "2":
            print()
            print("[INFO] Launching GUI Mode...")
            print()
            # Import and run GUI mode
            from gui_mode import run_gui
            run_gui()
            break

        else:
            print("[ERROR] اختار رقم صحيح (1 أو 2)")

    print()
    print("[INFO] Program ended. Thank you!")


if __name__ == "__main__":
    main()
