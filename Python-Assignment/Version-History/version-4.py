"""
============================================================
             PYTHON PROGRAMMING ASSIGNMENT

Course  : NQF Level 5 Cybersecurity
Version : 4 (Final)

Description:
This program demonstrates Python fundamentals including
number systems, mathematical operations, operator
precedence, integer division, modulus, and increment
operations.

This version has been refactored to improve readability,
maintainability, and modularity while preserving the
original assignment requirements.

============================================================
"""

import math


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def heading(title):
    """Display a formatted section heading."""
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


def arithmetic(num1, num2):
    """Display basic arithmetic operations."""
    print(f"{num1} + {num2} = {num1 + num2}")
    print(f"{num1} - {num2} = {num1 - num2}")
    print(f"{num1} × {num2} = {num1 * num2}")
    print(f"{num1} ÷ {num2} = {num1 / num2:.2f}")


def execution_summary():
    """Display the final execution summary."""

    print("\n" + "=" * 60)
    print("EXECUTION SUMMARY".center(60))
    print("=" * 60)

    print("✓ Task 1 Completed")
    print("✓ Task 2 Completed")
    print("✓ Task 3 Completed")
    print("✓ Task 4 Completed")
    print("✓ Task 5 Completed")

    print("\nStatus : SUCCESS")
    print("Result : All assignment tasks executed successfully.")

    print("=" * 60)
    print("Thank you for taking the time to review my assignment.".center(60))
    print("I hope you enjoyed reviewing it as much as I enjoyed".center(60))
    print("learning and building it.".center(60))
    print("=" * 60)

    print("\nFun Fact")
    print("-" * 60)
    print("There are only 10 types of people in the world:")
    print("Those who understand binary and those who don't. 😄")


# ============================================================
# TASK 1
# ============================================================

def task_1():
    """
    Demonstrates number base conversions and
    measurement unit conversions.
    """

    heading("TASK 1 - NUMBER BASES AND MEASUREMENT UNITS")

    print("\nDecimal to Binary")
    print("-" * 25)

    decimal_numbers = [25, 45, 127]

    for number in decimal_numbers:
        print(f"{number:<6} -> {bin(number)}")

    print("\nBinary to Decimal")
    print("-" * 25)

    binary_numbers = ["1101", "10101"]

    for binary in binary_numbers:
        print(f"{binary:<6} -> {int(binary, 2)}")

    print("\nDecimal to Hexadecimal")
    print("-" * 25)

    print(f"50     -> {hex(50)}")

    print("\nMeasurement Units")
    print("-" * 25)

    print(f"2 GB   = {2 * 1000} MB")
    print(f"5 kg   = {5 * 1000} g")


# ============================================================
# TASK 2
# ============================================================

def task_2():
    """
    Demonstrates arithmetic operations,
    mathematical expressions and the
    Pythagorean theorem.
    """

    heading("TASK 2 - MATHEMATICAL OPERATIONS")

    print("\nArithmetic (Integers)")
    print("-" * 25)
    arithmetic(8, 5)

    print("\nArithmetic (Real Numbers)")
    print("-" * 25)
    arithmetic(7.5, 2.3)

    print("\nExpressions")
    print("-" * 25)

    expression1 = 15 + 3 * (8 - 4)
    expression2 = 20 / 4 + 7

    print(f"15 + 3 × (8 - 4) = {expression1}")
    print(f"20 / 4 + 7 = {expression2}")

    print("\nCartesian Coordinates")
    print("-" * 25)

    print("A (2, 3)   -> Quadrant I")
    print("B (-4, 5)  -> Quadrant II")
    print("C (0, -6)  -> Negative Y-axis")

    print("\nPythagorean Theorem")
    print("-" * 25)

    point_a = (3, 4)
    point_b = (7, 1)

    distance = math.sqrt(
        (point_b[0] - point_a[0]) ** 2 +
        (point_b[1] - point_a[1]) ** 2
    )

    print(
        f"Distance between A{point_a} "
        f"and B{point_b} = {distance:.2f} units"
    )


# ============================================================
# TASK 3
# ============================================================

def task_3():
    """
    Demonstrates operator precedence.
    """

    heading("TASK 3 - OPERATOR PRECEDENCE")

    print(f"(12 / 4) × 3 + 5 - 6 = {(12 / 4) * 3 + 5 - 6}")
    print(f"3² + (7 - 2) × 5 = {3 ** 2 + (7 - 2) * 5}")
    print(f"10 / 2 × (5 - 1) + 7 - 3 = {10 / 2 * (5 - 1) + 7 - 3}")
    print(f"5 + 2³ × (4 - 2) = {5 + 2 ** 3 * (4 - 2)}")


# ============================================================
# TASK 4
# ============================================================

def task_4():
    """
    Demonstrates integer division,
    modulus and odd/even testing.
    """

    heading("TASK 4 - INTEGER DIVISION & MODULUS")

    print(f"27 // 5 = {27 // 5}")

    number = 17

    if number % 2 == 0:
        print(f"{number} is Even")
    else:
        print(f"{number} is Odd")

    print(f"50 % 7 = {50 % 7}")


# ============================================================
# TASK 5
# ============================================================

def task_5():
    """
    Demonstrates increment operations.
    """

    heading("TASK 5 - INCREMENT OPERATIONS")

    number = 5

    number += 1
    print(f"After first increment : {number}")

    number += 1
    print(f"After second increment: {number}")

    print("\nIncrementing by 2")

    number = 0

    while number < 20:
        number += 2
        print(number)


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():
    """Run all assignment tasks."""

    print("=" * 60)
    print("PYTHON PROGRAMMING ASSIGNMENT".center(60))
    print("Version 3.1".center(60))
    print("=" * 60)

    task_1()
    task_2()
    task_3()
    task_4()
    task_5()

    execution_summary()


if __name__ == "__main__":
    main()