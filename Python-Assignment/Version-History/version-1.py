# Task 1.1 - Convert decimal to binary
# 25 in binary:
# 25/2=12r1, 12/2=6r0, 6/2=3r0, 3/2=1r1, 1/2=0r1
# Reading remainders bottom to top: 25 = 11001
# 45 in binary:
# 45/2=22r1, 22/2=11r0, 11/2=5r1, 5/2=2r1, 2/2=1r0, 1/2=0r1
# Reading remainders bottom to top: 45 = 101101
# 127 in binary:
# 127/2=63r1, 63/2=31r1, 31/2=15r1, 15/2=7r1, 7/2=3r1, 3/2=1r1, 1/2=0r1
# Reading remainders bottom to top: 127 = 1111111
print(bin(25))
print(bin(45))
print(bin(127))

# 1101 in decimal:
# 1x2^3 + 1x2^2 + 0x2^1 + 1x2^0 = 8+4+0+1 = 13

# 10101 in decimal:
# 1x2^4 + 0x2^3 + 1x2^2 + 0x2^1 + 1x2^0 = 16+0+4+0+1 = 21
print(int('1101', 2))
print(int('10101', 2))

# 50 in hexadecimal:
# 50/16 = 3 remainder 2
# 50 = (3x16) + 2 = 48+2
# 50 (decimal) = 32 (hex) -> written as 0x32

print(hex(50))

# Task 1.2 - Measurement Units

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

# 2 Gigabytes to Megabytes:
# 1 GB = 1000 MB
# 2 GB = 2 x 1000 = 2000 MB

# 5 Kilograms to grams:
# 1 kg = 1000 g
# 5 kg = 5 x 1000 = 5000 g

# Task 2.1 - Arithmetic Expressions

# Basic operations with integers (8 and 5):
# 8 + 5 = 13
# 8 - 5 = 3
# 8 x 5 = 40
# 8 / 5 = 1.6

# Basic operations with real numbers (7.5 and 2.3):
# 7.5 + 2.3 = 9.8
# 7.5 - 2.3 = 5.2
# 7.5 x 2.3 = 17.25
# 7.5 / 2.3 = 3.26 (rounded)

# Solve: 15 + 3 x (8 - 4)
# = 15 + 3 x 4     (brackets first)
# = 15 + 12        (multiplication next)
# = 27

# Solve: 20 / 4 + 7
# = 5 + 7           (division first)
# = 12

print(8 + 5)
print(8 - 5)
print(8 * 5)
print(8 / 5)
print(7.5 + 2.3)
print(7.5 - 2.3)
print(7.5 * 2.3)
print(round(7.5 / 2.3, 2))
print(15 + 3 * (8 - 4))
print(20 / 4 + 7)

# Task 2.2 - Cartesian Coordinate System

# Points: A(2,3), B(-4,5), C(0,-6)

# A(2,3): x is positive, y is positive -> Quadrant I
# B(-4,5): x is negative, y is positive -> Quadrant II
# C(0,-6): x = 0, so it lies ON the y-axis (negative side),
#          not inside any quadrant

# Sketch description:
# A is 2 right, 3 up from origin (upper right area)
# B is 4 left, 5 up from origin (upper left area)
# C is 6 units straight down from origin, sitting exactly on the y-axis

# Task 2.3 - Pythagorean Theorem
# Distance between A(3,4) and B(7,1)

# d = sqrt((x2-x1)^2 + (y2-y1)^2)
# d = sqrt((7-3)^2 + (1-4)^2)
# d = sqrt(4^2 + (-3)^2)
# d = sqrt(16 + 9)
# d = sqrt(25)
# d = 5

import math
distance = math.sqrt((7-3)**2 + (1-4)**2)
print(distance)

# Task 3.1 - Apply Precedence (PEDMAS/BODMAS)

# Solve: (12/4) x 3 + 5 - 6
# = 3 x 3 + 5 - 6      (brackets first)
# = 9 + 5 - 6          (multiplication next)
# = 14 - 6
# = 8

# Solve: 3^2 + (7-2) x 5
# = 9 + (5) x 5        (brackets, then power)
# = 9 + 25             (multiplication next)
# = 34

print((12/4) * 3 + 5 - 6)
print(3**2 + (7-2) * 5)


# Task 3.2 - Logical Application (Python program)

# Solve: 10/2 x (5-1) + 7 - 3
# = 10/2 x 4 + 7 - 3      (brackets first)
# = 5 x 4 + 7 - 3         (division/mult, left to right)
# = 20 + 7 - 3
# = 24

# Solve: 5 + 2^3 x (4-2)
# = 5 + 2^3 x 2           (brackets first)
# = 5 + 8 x 2             (power next)
# = 5 + 16                (multiplication next)
# = 21

result1 = 10 / 2 * (5 - 1) + 7 - 3
result2 = 5 + 2 ** 3 * (4 - 2)
print(result1)
print(result2)

# Task 4.1 - Integer Division

# 27 / 5 = 5.4
# Integer division discards the remainder:
# 27 // 5 = 5

print(27 // 5)


# Task 4.2 - Modulus Operations

# (a) Check if a number is even or odd using modulus
n = 17
if n % 2 == 0:
    print(n, "is even")
else:
    print(n, "is odd")

# (b) Remainder when 50 is divided by 7
# 50 = (7x7) + 1  ->  7x7=49, remainder=1
print(50 % 7)

# Task 5.1 - Increment by 1

n = 5
n = n + 1
print(n)      # 6

n += 1
print(n)      # 7

# Note: Python has no ++ operator.
# In JavaScript, n++ would work the same as n += 1:
# let n = 7; n++;  // n becomes 8


# Task 5.2 - Increment by 2 until it reaches or exceeds 20

n = 0
while n < 20:
    n += 2
    print(n)