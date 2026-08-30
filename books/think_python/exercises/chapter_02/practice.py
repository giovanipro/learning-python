# Exercise 1: Part 1. The volume of a sphere with radius  r  is  43πr3 . What is the volume of a sphere with radius 5? Start with a variable named radius 
# and then assign the result to a variable named volume. Display the result. Add comments to indicate that radius is in centimeters 
# and volume in cubic centimeters.

import math

radius = 5  # centimeters
volume = (4 / 3) * math.pi * radius ** 3  # cubic centimeters

print(f"1 - A sphere with a radius of {radius} centimeters has a volume of {volume:.2f} cubic centimeters.")

# Exercise 2: Part 2. A rule of trigonometry says that for any value of  x ,  (cosx)2+(sinx)2=1 . Let's see if it's true for a specific value of  x  like 42.
# Create a variable named x with this value. Then use math.cos and math.sin to compute the sine and cosine of  x , and the sum of their squared.
# The result should be close to 1. It might not be exactly 1 because floating-point arithmetic is not exact---it is only approximately correct.


x = 42
cosine = math.cos(x)
sine = math.sin(x)

sum_of_squares = cosine ** 2 + sine ** 2

print('2 - Sum of their squares =', sum_of_squares)

# Exercise 3: Part 3. In addition to pi, the other variable defined in the math module is e, which represents the base of the natural logarithm, written
# in math notation as  e . If you are not familiar with this value, ask a virtual assistant "What is math.e?" Now let's compute  e2  three ways:
    
# Use math.e and the exponentiation operator (**).
# Use math.pow to raise math.e to the power 2.
# Use math.exp, which takes as an argument a value,  x , and computes  ex .

# You might notice that the last result is slightly different from the other two. See if you can find out which is correct.

print('3 - \nmath.e ** 2 =', math.e ** 2)
print('math.pow(math.e, 2) =', math.pow(math.e, 2))
print('math.exp(2) =', math.exp(2))

print("\nmath.exp(2) gives the most accurate result here.")