"""
============================================================
             PYTHON PROGRAMMING ASSIGNMENT

Course  : NQF Level 5 Cybersecurity
Version : version 6 Final

Description:
This program demonstrates Python fundamentals including
number systems, mathematical operations, operator
precedence, integer division, modulus, and increment
operations.

This version has been refactored to improve readability,
maintainability, and modularity while preserving the
original assignment requirements. Calculations now show
their working, not just the final answer.
============================================================
"""

import math


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def heading(title):
    """
    Purpose:
    Display a formatted section heading for a task.
    """
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


def arithmetic(num1, num2):
    """
    Purpose:
    Display the four basic arithmetic operations
    (addition, subtraction, multiplication, division)
    for two given numbers.
    """
    print(f"{num1} + {num2} = {num1 + num2}")
    print(f"{num1} - {num2} = {num1 - num2}")
    print(f"{num1} × {num2} = {num1 * num2}")
    print(f"{num1} ÷ {num2} = {num1 / num2:.2f}")


def execution_summary():
    """
    Purpose:
    Display a summary confirming that all tasks ran
    successfully, followed by a closing message.
    """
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
# TASK 1 - NUMBER BASES AND MEASUREMENT UNITS
# ============================================================

def task_1():
    """
    Purpose:
    Demonstrate number base conversions (binary, decimal,
    hexadecimal), the metric prefix scale from Giga to Pico,
    and two measurement unit conversions.
    """

    heading("TASK 1 - NUMBER BASES AND MEASUREMENT UNITS")

    print("\nDecimal to Binary")
    print("-" * 25)
    decimal_numbers = [25, 45, 127]
    for number in decimal_numbers:
        print(f"{number} (Decimal) = {bin(number)} (Binary)")

    print("\nBinary to Decimal")
    print("-" * 25)
    binary_numbers = ["1101", "10101"]
    for binary in binary_numbers:
        decimal = int(binary, 2)
        print(f"{binary} (Binary) = {decimal} (Decimal)")

    print("\nDecimal to Hexadecimal")
    print("-" * 25)
    decimal_value = 50
    print(f"{decimal_value} (Decimal) = {hex(decimal_value)} (Hexadecimal)")

    print("\nMetric Prefix Scale (Giga to Pico)")
    print("-" * 25)
    prefixes = [
        ("Giga", "G", 10**9),
        ("Mega", "M", 10**6),
        ("Kilo", "k", 10**3),
        ("Base unit", "-", 10**0),
        ("Milli", "m", 10**-3),
        ("Micro", "µ", 10**-6),
        ("Nano", "n", 10**-9),
        ("Pico", "p", 10**-12),
    ]
    for name, symbol, value in prefixes:
        print(f"{name:<10} ({symbol})  =  10^{math.log10(value):.0f}")

    print("\nMeasurement Unit Conversions")
    print("-" * 25)
    gigabytes = 2
    megabytes = gigabytes * 1000
    print(f"{gigabytes} GB = {megabytes} MB")

    kilograms = 5
    grams = kilograms * 1000
    print(f"{kilograms} kg = {grams} g")


# ============================================================
# TASK 2 - MATHEMATICAL OPERATIONS
# ============================================================

def task_2():
    """
    Purpose:
    Demonstrate arithmetic operations, mathematical
    expressions, Cartesian coordinates, and the Pythagorean
    theorem, showing the working behind each result.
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

    print("\nExpression: 15 + 3 × (8 - 4)")
    step_a = 8 - 4
    print(f"Step 1 (brackets)      : 8 - 4 = {step_a}")
    step_b = 3 * step_a
    print(f"Step 2 (multiplication): 3 × {step_a} = {step_b}")
    result1 = 15 + step_b
    print(f"Step 3 (addition)      : 15 + {step_b} = {result1}")
    print(f"Final Answer = {result1}")

    print("\nExpression: 20 / 4 + 7")
    step_a2 = 20 / 4
    print(f"Step 1 (division)      : 20 / 4 = {step_a2}")
    result2 = step_a2 + 7
    print(f"Step 2 (addition)      : {step_a2} + 7 = {result2}")
    print(f"Final Answer = {result2}")

    print("\nCartesian Coordinates")
    print("-" * 25)

    points = {"A": (2, 3), "B": (-4, 5), "C": (0, -6)}

    for label, (x, y) in points.items():
        if x == 0:
            location = "On the Y-axis"
        elif y == 0:
            location = "On the X-axis"
        elif x > 0 and y > 0:
            location = "Quadrant I"
        elif x < 0 and y > 0:
            location = "Quadrant II"
        elif x < 0 and y < 0:
            location = "Quadrant III"
        else:
            location = "Quadrant IV"

        print(f"{label} ({x}, {y})  ->  {location}")

    print("\nPythagorean Theorem")
    print("-" * 25)

    point_a = (3, 4)
    point_b = (7, 1)

    dx = point_b[0] - point_a[0]
    dy = point_b[1] - point_a[1]

    print(f"Formula     : d = √((x₂-x₁)² + (y₂-y₁)²)")
    print(f"Substitute  : d = √(({point_b[0]}-{point_a[0]})² + ({point_b[1]}-{point_a[1]})²)")
    print(f"Simplify    : d = √(({dx})² + ({dy})²)")
    print(f"Square      : d = √({dx ** 2} + {dy ** 2})")
    print(f"Add         : d = √({dx ** 2 + dy ** 2})")

    distance = math.sqrt(dx ** 2 + dy ** 2)
    print(f"Square Root : d = {distance:.2f}")
    print(
        f"Final Answer: Distance between A{point_a} "
        f"and B{point_b} = {distance:.2f} units"
    )


# ============================================================
# TASK 3 - OPERATOR PRECEDENCE (BODMAS / PEMDAS)
# ============================================================

def expr_bracket_division():
    """Solve: (12 / 4) × 3 + 5 - 6"""
    print("\nExpression: (12 / 4) × 3 + 5 - 6")
    step1 = 12 / 4
    print(f"Step 1 (brackets)      : 12 / 4 = {step1}")
    step2 = step1 * 3
    print(f"Step 2 (multiplication): {step1} × 3 = {step2}")
    step3 = step2 + 5
    print(f"Step 3 (addition)      : {step2} + 5 = {step3}")
    step4 = step3 - 6
    print(f"Step 4 (subtraction)   : {step3} - 6 = {step4}")
    print(f"Final Answer = {step4}")


def expr_exponent_bracket():
    """Solve: 3² + (7 - 2) × 5"""
    print("\nExpression: 3² + (7 - 2) × 5")
    step1 = 3 ** 2
    print(f"Step 1 (exponent)      : 3² = {step1}")
    step2 = 7 - 2
    print(f"Step 2 (brackets)      : 7 - 2 = {step2}")
    step3 = step2 * 5
    print(f"Step 3 (multiplication): {step2} × 5 = {step3}")
    step4 = step1 + step3
    print(f"Step 4 (addition)      : {step1} + {step3} = {step4}")
    print(f"Final Answer = {step4}")


def expr_division_chain():
    """Solve: 10 / 2 × (5 - 1) + 7 - 3"""
    print("\nExpression: 10 / 2 × (5 - 1) + 7 - 3")
    step1 = 5 - 1
    print(f"Step 1 (brackets)      : 5 - 1 = {step1}")
    step2 = 10 / 2
    print(f"Step 2 (division)      : 10 / 2 = {step2}")
    step3 = step2 * step1
    print(f"Step 3 (multiplication): {step2} × {step1} = {step3}")
    step4 = step3 + 7
    print(f"Step 4 (addition)      : {step3} + 7 = {step4}")
    step5 = step4 - 3
    print(f"Step 5 (subtraction)   : {step4} - 3 = {step5}")
    print(f"Final Answer = {step5}")


def expr_exponent_chain():
    """Solve: 5 + 2³ × (4 - 2)"""
    print("\nExpression: 5 + 2³ × (4 - 2)")
    step1 = 4 - 2
    print(f"Step 1 (brackets)      : 4 - 2 = {step1}")
    step2 = 2 ** 3
    print(f"Step 2 (exponent)      : 2³ = {step2}")
    step3 = step2 * step1
    print(f"Step 3 (multiplication): {step2} × {step1} = {step3}")
    step4 = 5 + step3
    print(f"Step 4 (addition)      : 5 + {step3} = {step4}")
    print(f"Final Answer = {step4}")


def task_3():
    """
    Purpose:
    Demonstrate operator precedence (BODMAS/PEMDAS) by
    evaluating each expression one step at a time, using a
    dedicated function per expression to keep variables
    scoped and results traceable.
    """
    heading("TASK 3 - OPERATOR PRECEDENCE")

    print("\nApply Precedence")
    print("-" * 25)
    expr_bracket_division()
    expr_exponent_bracket()

    print("\nLogical Application")
    print("-" * 25)
    expr_division_chain()
    expr_exponent_chain()


# ============================================================
# TASK 4 - INTEGER DIVISION & MODULUS
# ============================================================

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

# ============================================================
# TASK 5 - INCREMENT OPERATIONS
# ============================================================
# ============================================================
# TASK 5 - INCREMENT OPERATIONS
# ============================================================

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

# ============================================================
# MAIN PROGRAM
# ============================================================

def main():
    """
    Purpose:
    Run all five assignment tasks in order, then display
    the execution summary.
    """

    print("=" * 60)
    print("PYTHON PROGRAMMING ASSIGNMENT".center(60))
    print("Version 4 (Final)".center(60))
    print("=" * 60)

    task_1()
    task_2()
    task_3()
    task_4()
    task_5()

    execution_summary()


if __name__ == "__main__":
    main()