#Base
print("Hello, World!")

# You might wonder what round does if a number ends in 0.5...

#print(round(44.5)) # 44
#print(round(45.5)) # 46
#print(round(1.25, 1)) # 1.2
#print(round(1.35, 1)) # 1.4

#Answer: If a value is exactly halfway between two possible results, round() chooses the one with an even last digit.

# 1 You can use a minus sign to make a negative number like -2. What happens if you put a plus sign before a number? What about 2++2?

#print(+2) # 2
#Answer: the plus sign does not change the number.

#print(2++2) # 4
#Answer: ++ doesn't increment, Python reads this as 2 + (+2)

# 2 What happens if you have two values with no operator between them, like 4 2?

#print(4 2) 
#SyntaxError: invalid syntax. Perhaps you forgot a comma?

# 3 If you call a function like round(42.5), what happens if you leave out one or both parentheses?

#round 42.5 
#SyntaxError: invalid syntax

# Types

#print(type(765)) # int
#print(type(2.718)) # float
#print(type('2 pi')) # str / string
#print(type(abs(-7))) # int
#print(type(abs(-7.0))) # float
#print(type(abs)) # built-in function
#print(type(int)) # type
#print(type(type)) # type