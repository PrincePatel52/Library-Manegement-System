"""
data.py
-------
Central in-memory data store shared across all modules.
All modules import `books`, `issued_records`, and `issue_counter` from here.
"""

# Book records
# Structure: { book_id: { title, author, total_copies, available_copies } }
books = {
    "B001": {"title": "Python Programming",  "author": "Guido van Rossum",   "total_copies": 3, "available_copies": 3},
    "B002": {"title": "Data Structures",     "author": "Thomas Cormen",      "total_copies": 2, "available_copies": 2},
    "B003": {"title": "Operating Systems",   "author": "Andrew Tanenbaum",   "total_copies": 4, "available_copies": 4},
    "B004": {"title": "Database Systems",    "author": "Ramez Elmasri",      "total_copies": 2, "available_copies": 2},
    "B005": {"title": "Computer Networks",   "author": "Andrew Tanenbaum",   "total_copies": 3, "available_copies": 3},
}

# Issued records
# Structure: { issue_id: { book_id, student_name, issue_date, due_date, returned, [return_date], [fine] } }
issued_records = {}

# Auto-increment counter for issue IDs  (I0001, I0002, …)
issue_counter = 1
