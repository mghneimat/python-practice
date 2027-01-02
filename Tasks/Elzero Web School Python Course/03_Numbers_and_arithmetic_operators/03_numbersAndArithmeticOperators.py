'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/numbers-arithmetic-operators
'''

'''
Task_19
Print each type of number on a separate line.
'''

print(type(10))
print(type(10.5))
print(type(3 + 1j))
print("#"*100)

'''
Task_20
Print the imaginary part of the complex number "1+2j" on the first line, and print the real part on 
the second line.
'''

complex_number = 1 + 2j
print(f"Imaginary Part Is: {complex_number.imag}\nReal Part Is: {complex_number.real}")
print("#"*100)

'''
Task_21
Convert the number 10 into a floating-point number, with ten digits after the decimal point.

num = 10

# Needed Output
# 10.0000000000
'''

num = 10
print(f"{float(num):.10f}")
print("#"*100)

'''
Task_22
Convert the number 159.650 into an integer and print it on the first line. On the second line, print its type 
to verify that it is an integer.

num = 159.650

# Needed Output
# 159
# <class 'int'>
'''

num = 159.650
print(int(num))
print(type(int(num)))
print("#"*100)

'''
Task_23
Replace the question marks with the appropriate arithmetic operators to achieve the correct results in the following examples:

100 ? 115 = -15
50 ? 30 = 1500
21 ? 4 = 1
110 ? 11 = 10
97 ? 20 = 4
'''

print(100 - 115)
print(50 * 30)
print(21 % 4)
print(int(110 / 11))
print(97 // 20)
print("#"*100)