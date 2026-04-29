"""
transactions.py
---------------
Book transactions: issue a book to a student, return a book with fine calculation.
Reads/writes shared `books` and `issued_records` from data.py.
"""

from datetime import datetime, timedelta

import data
from books import view_all_books
from fine import calculate_fine
from display import print_header, print_section

DATE_FMT = "%Y-%m-%d"


def issue_book():
    """Issue a book to a student with name, date, and loan duration."""
    print_header("📤  ISSUE BOOK")
    view_all_books()

    # ── Select book ──────────────────────────────────────────────────
    book_id = input("\n  Enter Book ID to issue: ").strip().upper()
    if book_id not in data.books:
        print("  ⚠  Book ID not found.")
        return
    if data.books[book_id]["available_copies"] <= 0:
        print(f"  ⚠  No copies of '{data.books[book_id]['title']}' are currently available.")
        return

    # ── Student details ───────────────────────────────────────────────
    student_name = input("  Student Name             : ").strip()
    if not student_name:
        print("  ⚠  Student name cannot be empty.")
        return

    # ── Issue date ────────────────────────────────────────────────────
    issue_date_str = input("  Issue Date (YYYY-MM-DD)  [blank = today]: ").strip()
    if not issue_date_str:
        issue_date     = datetime.today()
        issue_date_str = issue_date.strftime(DATE_FMT)
    else:
        try:
            issue_date = datetime.strptime(issue_date_str, DATE_FMT)
        except ValueError:
            print("  ⚠  Invalid date format. Use YYYY-MM-DD.")
            return

    # ── Loan duration ─────────────────────────────────────────────────
    try:
        duration = int(input("  Loan Duration (days)     : "))
        if duration <= 0:
            raise ValueError
    except ValueError:
        print("  ⚠  Duration must be a positive integer.")
        return

    # ── Create record ─────────────────────────────────────────────────
    due_date = issue_date + timedelta(days=duration)
    issue_id = f"I{data.issue_counter:04d}"
    data.issue_counter += 1

    data.issued_records[issue_id] = {
        "book_id":      book_id,
        "student_name": student_name,
        "issue_date":   issue_date_str,
        "due_date":     due_date.strftime(DATE_FMT),
        "returned":     False,
    }
    data.books[book_id]["available_copies"] -= 1

    # ── Receipt ───────────────────────────────────────────────────────
    print_section("📋  Issue Receipt")
    print(f"  Issue ID     : {issue_id}")
    print(f"  Book         : {data.books[book_id]['title']}  ({book_id})")
    print(f"  Student      : {student_name}")
    print(f"  Issue Date   : {issue_date_str}")
    print(f"  Due Date     : {due_date.strftime(DATE_FMT)}  ({duration} days)")
    print(f"\n  ✅  Book issued successfully.")


def return_book():
    """Accept a book return and calculate any applicable fine."""
    print_header("📥  RETURN BOOK")

    active = {iid: rec for iid, rec in data.issued_records.items() if not rec["returned"]}
    if not active:
        print("  No books are currently issued.")
        return

    # ── Show active issues ────────────────────────────────────────────
    print(f"\n  {'Issue ID':<10} {'Book ID':<8} {'Title':<28} {'Student':<20} {'Due Date'}")
    print("  " + "─" * 85)
    for iid, rec in active.items():
        title = data.books[rec["book_id"]]["title"]
        print(f"  {iid:<10} {rec['book_id']:<8} {title:<28} {rec['student_name']:<20} {rec['due_date']}")

    # ── Select issue ──────────────────────────────────────────────────
    issue_id = input("\n  Enter Issue ID to return: ").strip().upper()
    if issue_id not in active:
        print("  ⚠  Issue ID not found or already returned.")
        return

    # ── Return date ───────────────────────────────────────────────────
    return_date_str = input("  Return Date (YYYY-MM-DD) [blank = today]: ").strip()
    if not return_date_str:
        return_date_str = datetime.today().strftime(DATE_FMT)
    else:
        try:
            datetime.strptime(return_date_str, DATE_FMT)
        except ValueError:
            print("  ⚠  Invalid date format. Use YYYY-MM-DD.")
            return

    # ── Process return ────────────────────────────────────────────────
    rec  = data.issued_records[issue_id]
    fine = calculate_fine(rec["due_date"], return_date_str)

    rec["returned"]    = True
    rec["return_date"] = return_date_str
    rec["fine"]        = fine
    data.books[rec["book_id"]]["available_copies"] += 1

    # ── Summary ───────────────────────────────────────────────────────
    print_section("📋  Return Summary")
    print(f"  Issue ID     : {issue_id}")
    print(f"  Book         : {data.books[rec['book_id']]['title']}")
    print(f"  Student      : {rec['student_name']}")
    print(f"  Due Date     : {rec['due_date']}")
    print(f"  Return Date  : {return_date_str}")

    if fine > 0:
        overdue_days = (
            datetime.strptime(return_date_str, DATE_FMT) -
            datetime.strptime(rec["due_date"],  DATE_FMT)
        ).days
        print(f"\n  ⚠  Overdue by {overdue_days} day(s)")
        print(f"  💰  Fine Due  : ₹{fine}")
    else:
        print(f"\n  ✅  Returned on time. No fine.")


def view_issued_records():
    """Display all issue/return records with status."""
    print_header("📋  ALL ISSUED RECORDS")

    if not data.issued_records:
        print("  No records found.")
        return

    for iid, rec in data.issued_records.items():
        status = "✅ Returned" if rec["returned"] else "⏳ Issued"
        title  = data.books[rec["book_id"]]["title"]

        print(f"\n  Issue ID   : {iid}  [{status}]")
        print(f"  Book       : {title}  ({rec['book_id']})")
        print(f"  Student    : {rec['student_name']}")
        print(f"  Issue Date : {rec['issue_date']}   Due: {rec['due_date']}")

        if rec["returned"]:
            fine_str = f"₹{rec.get('fine', 0)}" if rec.get("fine", 0) > 0 else "None"
            print(f"  Returned   : {rec.get('return_date', '—')}   Fine: {fine_str}")

        print("  " + "─" * 50)
