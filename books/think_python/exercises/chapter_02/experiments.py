# 1 We've seen that n = 17 is legal. What about 17 = n?

#17 = n
#SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?

#n = 1
#print(17 == n)

#Output: False
# The suggestion "==" can be used to verify if 17 is equal n

# 2 How about x = y = 1?

#x = y = 1
#print(x, y)

#Output: 1 1

# 3 In some languages every statement ends with a semi-colon (;). What happens if you put a semi-colon at the end of a Python statement?

#print('Test');
#Nothing happens. It's allowed, but unnecessary

# 4 What if you put a period at the end of a statement?

#print('Test'). 
#SyntaxError: invalid syntax ; Because "." is used to get an attribute

# 5 What happens if you spell the name of a module wrong and try to import maath?

#import maath
#ModuleNotFoundError: No module named 'maath'