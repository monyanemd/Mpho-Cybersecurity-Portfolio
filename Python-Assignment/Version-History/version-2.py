import math

# =========================================================
# TASK 1: NUMBER BASES AND MEASUREMENT UNITS
# =========================================================
print("\n--- Task 1.1: Decimal to Binary ---")

# 25 in binary:
# 25/2=12r1, 12/2=6r0, 6/2=3r0, 3/2=1r1, 1/2=0r1
# Reading remainders bottom to top: 25 = 11001
num1 = 25

# 45 in binary:
# 45/2=22r1, 22/2=11r0, 11/2=5r1, 5/2=2r1, 2/2=1r0, 1/2=0r1
# Reading remainders bottom to top: 45 = 101101
num2 = 45

# 127 in binary:
# 127/2=63r1, 63/2=31r1, 31/2=15r1, 15/2=7r1, 7/2=3r1, 3/2=1r1, 1/2=0r1
# Reading remainders bottom to top: 127 = 1111111
num3 = 127

print(f"{num1} in binary: {bin(num1)}")
print(f"{num2} in binary: {bin(num2)}")
print(f"{num3} in binary: {bin(num3)}")

print("\n--- Task 1.1: Binary to Decimal ---")

# 1101 in decimal:
# 1x2^3 + 1x2^2 + 0x2^1 + 1x2^0 = 8+4+0+1 = 13
bin1 = '1101'

# 10101 in decimal:
# 1x2^4 + 0x2^3 + 1x2^2 + 0x2^1 + 1x2^0 = 16+0+4+0+1 = 21
bin2 = '10101'

print(f"{bin1} (binary) in decimal: {int(bin1, 2)}")
print(f"{bin2} (binary) in decimal: {int(bin2, 2)}")

print("\n--- Task 1.1: Decimal to Hexadecimal ---")

# 50 in hexadecimal:
# 50/16 = 3 remainder 2
# 50 = (3x16) + 2 = 48+2
# 50 (decimal) = 32 (hex) -> written as 0x32
num4 = 50
print(f"{num4} in hexadecimal: {hex(num4)}")

print("\n--- Task 1.2: Measurement Units ---")

# Metric prefixes (Tera down to Pico):
# Tera (T)  = 10^12
# Giga (G)  = 10^9
# Mega (M)  = 10^6
# Kilo (k)  = 10^3
# base unit = 10^0
# Milli (m) = 10^-3
# Micro (u) = 10^-6
# Nano (n)  = 10^-9
# Pico (p)  = 10^-12

# 2 Gigabytes to Megabytes: 1 GB = 1000 MB
gigabytes = 2
megabytes = gigabytes * 1000
print(f"{gigabytes} GB = {megabytes} MB")

# 5 Kilograms to grams: 1 kg = 1000 g
kilograms = 5
grams = kilograms * 1000
print(f"{kilograms} kg = {grams} g")


# =========================================================
# TASK 2: BASIC MATHEMATICAL OPERATIONS
# =========================================================
print("\n--- Task 2.1: Arithmetic Expressions (Integers) ---")

a = 8
b = 5
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} x {b} = {a * b}")
print(f"{a} / {b} = {round(a / b, 2)}")

print("\n--- Task 2.1: Arithmetic Expressions (Real Numbers) ---")

x = 7.5
y = 2.3
print(f"{x} + {y} = {round(x + y, 2)}")
print(f"{x} - {y} = {round(x - y, 2)}")
print(f"{x} x {y} = {round(x * y, 2)}")
print(f"{x} / {y} = {round(x / y, 2)}")

print("\n--- Task 2.1: Solve Given Expressions ---")

# Solve: 15 + 3 x (8 - 4)
# = 15 + 3 x 4     (brackets first)
# = 15 + 12        (multiplication next)
# = 27
expr1 = 15 + 3 * (8 - 4)
print(f"15 + 3 x (8 - 4) = {expr1}")

# Solve: 20 / 4 + 7
# = 5 + 7           (division first)
# = 12
expr2 = 20 / 4 + 7
print(f"20 / 4 + 7 = {expr2}")

print("\n--- Task 2.2: Cartesian Coordinate System ---")

point_a = (2, 3)
point_b = (-4, 5)
point_c = (0, -6)

# A(2,3): x is positive, y is positive -> Quadrant I
# B(-4,5): x is negative, y is positive -> Quadrant II
# C(0,-6): x = 0, so it lies ON the y-axis (negative side), not inside any quadrant
print(f"A{point_a} is in Quadrant I")
print(f"B{point_b} is in Quadrant II")
print(f"C{point_c} lies on the negative y-axis (not inside a quadrant)")

print("\n--- Task 2.3: Pythagorean Theorem ---")

# Distance between A(3,4) and B(7,1)
# d = sqrt((x2-x1)^2 + (y2-y1)^2)
# d = sqrt((7-3)^2 + (1-4)^2)
# d = sqrt(4^2 + (-3)^2)
# d = sqrt(16 + 9)
# d = sqrt(25)
# d = 5
pa = (3, 4)
pb = (7, 1)

x_difference = pb[0] - pa[0]
y_difference = pb[1] - pa[1]
x_diff_squared = x_difference ** 2
y_diff_squared = y_difference ** 2
sum_of_squares = x_diff_squared + y_diff_squared
distance = math.sqrt(sum_of_squares)

print(f"Difference in x: {pb[0]} - {pa[0]} = {x_difference}")
print(f"Difference in y: {pb[1]} - {pa[1]} = {y_difference}")
print(f"(Difference in x) squared: {x_difference}^2 = {x_diff_squared}")
print(f"(Difference in y) squared: {y_difference}^2 = {y_diff_squared}")
print(f"Sum of squares: {x_diff_squared} + {y_diff_squared} = {sum_of_squares}")
print(f"Distance = square root of {sum_of_squares} = {distance}")


# =========================================================
# TASK 3: OPERATOR PRECEDENCE
# =========================================================
print("\n--- Task 3.1: Apply Precedence (PEDMAS/BODMAS) ---")

# Solve: (12/4) x 3 + 5 - 6
# = 3 x 3 + 5 - 6      (brackets first)
# = 9 + 5 - 6          (multiplication next)
# = 14 - 6
# = 8
precedence1 = (12 / 4) * 3 + 5 - 6
print(f"(12/4) x 3 + 5 - 6 = {precedence1}")

# Solve: 3^2 + (7-2) x 5
# = 9 + (5) x 5        (brackets, then power)
# = 9 + 25             (multiplication next)
# = 34
precedence2 = 3**2 + (7 - 2) * 5
print(f"3^2 + (7-2) x 5 = {precedence2}")

print("\n--- Task 3.2: Logical Application (Python Program) ---")

# Solve: 10/2 x (5-1) + 7 - 3
# = 10/2 x 4 + 7 - 3      (brackets first)
# = 5 x 4 + 7 - 3         (division/mult, left to right)
# = 20 + 7 - 3
# = 24
result1 = 10 / 2 * (5 - 1) + 7 - 3
print(f"10/2 x (5-1) + 7 - 3 = {result1}")

# Solve: 5 + 2^3 x (4-2)
# = 5 + 2^3 x 2           (brackets first)
# = 5 + 8 x 2             (power next)
# = 5 + 16                (multiplication next)
# = 21
result2 = 5 + 2 ** 3 * (4 - 2)
print(f"5 + 2^3 x (4-2) = {result2}")


# =========================================================
# TASK 4: INTEGER DIVISION AND MODULUS
# =========================================================
print("\n--- Task 4.1: Integer Division ---")

# 27 / 5 = 5.4
# Integer division discards the remainder: 27 // 5 = 5
dividend = 27
divisor = 5
print(f"{dividend} // {divisor} = {dividend // divisor}")

print("\n--- Task 4.2: Modulus Operations ---")

# (a) Check if a number is even or odd using modulus
n = 17
if n % 2 == 0:
    print(f"{n} is even")
else:
    print(f"{n} is odd")

# (b) Remainder when 50 is divided by 7
# 50 = (7x7) + 1  ->  7x7=49, remainder=1
num_a = 50
num_b = 7
print(f"{num_a} % {num_b} = {num_a % num_b}")


# =========================================================
# TASK 5: INCREMENT OPERATIONS
# =========================================================
print("\n--- Task 5.1: Increment by 1 ---")

n = 5
n = n + 1
print(f"n = n + 1 -> n = {n}")

n += 1
print(f"n += 1 -> n = {n}")

# Note: Python has no ++ operator.
# In JavaScript, n++ works the same as n += 1:
# let n = 7; n++;  // n becomes 8
print("Note: Python has no ++ operator (n++ is valid in JavaScript, not Python)")

print("\n--- Task 5.2: Increment by 2 until it reaches or exceeds 20 ---")

n = 0
while n < 20:
    n += 2
    print(f"n = {n}")