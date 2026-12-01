"""
============================================================
             PYTHON PROGRAMMING ASSIGNMENT

Course  : NQF Level 5 Cybersecurity

Task 3.2 - Logical Application (Operator Precedence)
============================================================
"""


def heading(title):
    """Display a formatted section heading for a task."""
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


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


def task_3_2():
    """
    Purpose:
    Demonstrate the Logical Application half of Task 3,
    evaluating each expression one step at a time.
    """
    heading("TASK 3.2 - LOGICAL APPLICATION")
    expr_division_chain()
    expr_exponent_chain()


if __name__ == "__main__":
    task_3_2()
