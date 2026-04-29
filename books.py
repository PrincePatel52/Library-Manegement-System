"""
books.py
--------
Book management: view all books, add a new book, search books.
Reads and writes the shared `books` dictionary from data.py.
"""

import data
from display import print_header


def view_all_books():
    """Display all books in the library with availability."""
    print_header("📚  ALL BOOKS IN LIBRARY")

    if not data.books:
        print("  No books found.")
        return

    print(f"  {'ID':<8} {'Title':<30} {'Author':<22} {'Total':>5} {'Avail':>5}")
    print("  " + "─" * 75)
    for bid, info in data.books.items():
        print(
            f"  {bid:<8} {info['title']:<30} {info['author']:<22} "
            f"{info['total_copies']:>5} {info['available_copies']:>5}"
        )


def add_book():
    """Prompt the user to add a new book to the library."""
    print_header("➕  ADD NEW BOOK")

    book_id = input("  Enter Book ID (e.g. B006): ").strip().upper()
    if book_id in data.books:
        print(f"  ⚠  Book ID '{book_id}' already exists.")
        return

    title  = input("  Title  : ").strip()
    author = input("  Author : ").strip()
    try:
        copies = int(input("  Number of copies : "))
        if copies <= 0:
            raise ValueError
    except ValueError:
        print("  ⚠  Invalid number of copies.")
        return

    data.books[book_id] = {
        "title":            title,
        "author":           author,
        "total_copies":     copies,
        "available_copies": copies,
    }
    print(f"\n  ✅  Book '{title}' added successfully with ID {book_id}.")


def search_book():
    """Search books by title or author keyword."""
    print_header("🔍  SEARCH BOOK")

    keyword = input("  Enter title or author keyword: ").strip().lower()
    results = {
        bid: info
        for bid, info in data.books.items()
        if keyword in info["title"].lower() or keyword in info["author"].lower()
    }

    if not results:
        print("  No matching books found.")
        return

    print(f"\n  {'ID':<8} {'Title':<30} {'Author':<22} {'Total':>5} {'Avail':>5}")
    print("  " + "─" * 75)
    for bid, info in results.items():
        print(
            f"  {bid:<8} {info['title']:<30} {info['author']:<22} "
            f"{info['total_copies']:>5} {info['available_copies']:>5}"
        )
