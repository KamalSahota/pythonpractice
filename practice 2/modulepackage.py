#modulepackage.py
from utils import math_tools

x=int(input("Please input first number: "))
y=int(input("Please input second number: "))

print(f"addition of {x} and {y} is {math_tools.add(x,y)}")
print(f"subtraction of {x} and {y} is {math_tools.subtract(x,y)}")
print(f"multiplication of {x} and {y} is {math_tools.multiplication(x,y)}")
print(f"division of {x} and {y} is {math_tools.division(x,y)}")
print(f"remainder of {x} and {y} is {math_tools.remainder(x,y)}")

