"""
fine.py
-------
Progressive fine calculation for overdue books.

Fine rates (per day):
  Week 1  (Day  1–7)  → ₹5 / day
  Week 2  (Day  8–14) → ₹10 / day
  Week 3  (Day 15–21) → ₹15 / day
  Week 4+ (Day 22+)   → ₹20 / day
"""

from datetime import datetime

# (week_number, rate_per_day)
FINE_PER_WEEK = [
    (1,  5),
    (2, 10),
    (3, 15),
    (4, 20),
]

DATE_FMT = "%Y-%m-%d"


def calculate_fine(due_date_str: str, return_date_str: str) -> int:
    """
    Return total fine (₹) for a book returned after its due date.

    Args:
        due_date_str    : Due date as 'YYYY-MM-DD'
        return_date_str : Actual return date as 'YYYY-MM-DD'

    Returns:
        Integer fine amount in ₹ (0 if returned on time or early).
    """
    due = datetime.strptime(due_date_str,    DATE_FMT)
    ret = datetime.strptime(return_date_str, DATE_FMT)
    overdue_days = (ret - due).days

    if overdue_days <= 0:
        return 0

    fine = 0
    for week_num, rate in FINE_PER_WEEK:
        week_start = (week_num - 1) * 7 + 1
        week_end   =  week_num      * 7
        days_in_bracket = min(overdue_days, week_end) - max(0, week_start - 1)
        if days_in_bracket <= 0:
            break
        fine += days_in_bracket * rate

    # Beyond 4 weeks: apply the highest bracket rate
    if overdue_days > 28:
        fine += (overdue_days - 28) * 20

    return fine


def fine_chart():
    """Print the fine rate chart to the console."""
    from display import print_header
    print_header("💰  FINE RATE CHART")
    print(f"\n  {'Overdue Period':<25} {'Rate per Day':>15}   {'Example (7 days)':>20}")
    print("  " + "─" * 65)
    print(f"  {'Week 1  (Day 1–7)':<25} {'₹5':>15}   {'₹35':>20}")
    print(f"  {'Week 2  (Day 8–14)':<25} {'₹10':>15}   {'₹70':>20}")
    print(f"  {'Week 3  (Day 15–21)':<25} {'₹15':>15}   {'₹105':>20}")
    print(f"  {'Week 4+ (Day 22+)':<25} {'₹20':>15}   {'₹140':>20}")
    print(f"\n  Example: 20 days overdue = 7×₹5 + 7×₹10 + 6×₹15 = ₹35+₹70+₹90 = ₹195")
