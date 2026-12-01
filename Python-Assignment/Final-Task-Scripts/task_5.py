"""
============================================================
             PYTHON PROGRAMMING ASSIGNMENT

Course  : NQF Level 5 Cybersecurity

Task 5 - Increment Operations
============================================================
"""


def heading(title):
    """Display a formatted section heading for a task."""
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


def increment_by_one():
    """Demonstrate three ways to increment a number by 1."""
    print("\nIncrement by 1 - Three Methods")
    print("-" * 25)

    number = 5
    print(f"Starting value: {number}")

    number = number + 1
    print(f"Method 1 - n = n + 1  ->  {number}")

    number += 1
    print(f"Method 2 - n += 1     ->  {number}")

    print("Method 3 - n++        ->  Not valid in Python.")
    print("Python has no increment operator; n++ is a "
          "C/Java/JavaScript construct. The JavaScript")
    print("equivalent would be: let n = 5; n++; // n is now 6")


def increment_by_two():
    """Increment a number by 2 in a loop until it reaches 20."""
    print("\nIncrement by 2 (while number < 20)")
    print("-" * 25)

    number = 0
    while number < 20:
        number += 2
        print(number)


def task_5():
    """
    Purpose:
    Demonstrate increment operations: all three requested
    styles for incrementing by 1 (n = n + 1, n += 1, n++),
    followed by a while loop incrementing by 2 until 20.
    """
    heading("TASK 5 - INCREMENT OPERATIONS")
    increment_by_one()
    increment_by_two()


if __name__ == "__main__":
    task_5()

