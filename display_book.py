"""
display.py
----------
UI helper functions: headers, dividers, pause prompt.
Keeps all console formatting in one place.
"""

DIVIDER = "─" * 60
WIDE    = "═" * 60


def print_header(title: str):
    """Print a bold section header."""
    print(f"\n{WIDE}")
    print(f"  {title}")
    print(WIDE)


def print_section(title: str):
    """Print a lighter sub-section header."""
    print(f"\n{DIVIDER}")
    print(f"  {title}")
    print(DIVIDER)


def pause():
    """Wait for the user to press Enter before returning to the menu."""
    input("\n  Press Enter to continue...")


MENU = """
  ╔══════════════════════════════════════╗
  ║      LIBRARY MANAGEMENT SYSTEM      ║
  ╠══════════════════════════════════════╣
  ║  1. View All Books                  ║
  ║  2. Add New Book                    ║
  ║  3. Issue Book                      ║
  ║  4. Return Book                     ║
  ║  5. View All Issue Records          ║
  ║  6. Search Book                     ║
  ║  7. Fine Rate Chart                 ║
  ║  0. Exit                            ║
  ╚══════════════════════════════════════╝
"""
