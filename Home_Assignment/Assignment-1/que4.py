"""Write a program to take a single number as input and display:
I. Cube of the number
II. Cube root of the number
III. Natural logarithm of the number
IV. Base-2 logarithm of the number
V. The number raised to the power of 6"""

import math

num = float(input("Enter a number: "))

print("Cube:", num ** 3)

if num >= 0:
    print("Cube Root:", num ** (1/3))
else:
    print("Cube Root:", -(-num) ** (1/3))

if num > 0:
    print("Natural Logarithm:", math.log(num))
    print("Base-2 Logarithm:", math.log2(num))
else:
    print("Logarithms are not defined for non-positive numbers")

print("Power 6:", num ** 6)