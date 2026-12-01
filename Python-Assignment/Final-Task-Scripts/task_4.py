"""
============================================================
             PYTHON PROGRAMMING ASSIGNMENT

Course  : NQF Level 5 Cybersecurity

Task 4 - Integer Division & Modulus
============================================================
"""


def heading(title):
    """Display a formatted section heading for a task."""
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


def integer_division():
    """Divide 27 by 5 and discard the remainder."""
    print("\nInteger Division (//)")
    print("-" * 25)
    dividend = 27
    divisor = 5
    result = dividend // divisor
    print(f"{dividend} // {divisor} = {result}")
    print(f"({dividend} divided by {divisor} is {result} remainder "
          f"{dividend % divisor}, so the whole part is {result})")


def modulus_operations():
    """Find the remainder of 50 / 7, and test a number for odd/even."""
    print("\nModulus (%)")
    print("-" * 25)
    dividend = 50
    divisor = 7
    remainder = dividend % divisor
    print(f"{dividend} % {divisor} = {remainder}")

    print("\nOdd / Even Test")
    print("-" * 25)
    number = 17
    print(f"Method: {number} % 2 checks the remainder when divided by 2.")
    if number % 2 == 0:
        print(f"{number} % 2 = {number % 2}  ->  {number} is Even")
    else:
        print(f"{number} % 2 = {number % 2}  ->  {number} is Odd")


def task_4():
    """
    Purpose:
    Demonstrate integer division and modulus, each with the
    operands initialised as variables before the operation
    runs, followed by an odd/even test.
    """
    heading("TASK 4 - INTEGER DIVISION & MODULUS")
    integer_division()
    modulus_operations()


if __name__ == "__main__":
    task_4()

