"""
main.py
-------
Entry point for the Library Management System.
Runs the main menu loop and delegates to the appropriate module.

Project structure:
    main.py          ← Entry point  (this file)
    data.py          ← Shared in-memory data store
    display.py       ← UI helpers (headers, menu text, pause)
    books.py         ← Book management  (view / add / search)
    transactions.py  ← Transactions     (issue / return / records)
    fine.py          ← Fine calculation + fine chart

Usage:
    python main.py
"""

from display      import MENU, pause
from books        import view_all_books, add_book, search_book
from transactions import issue_book, return_book, view_issued_records
from fine         import fine_chart


def main():
    """Run the Library Management System menu loop."""
    while True:
        print(MENU)
        choice = input("  Enter your choice: ").strip()

        if   choice == "1":
            view_all_books()
        elif choice == "2":
            add_book()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            view_issued_records()
        elif choice == "6":
            search_book()
        elif choice == "7":
            fine_chart()
        elif choice == "0":
            print("\n  👋  Goodbye! Exiting Library System.\n")
            break
        else:
            print("  ⚠  Invalid choice. Please enter 0–7.")

        pause()


if __name__ == "__main__":
    main()
