'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/operators-type-conversion
'''

'''
Task_43
In the first 4 lines, use the `bool()` method to print 4 different data types that evaluate to `True`.
In lines 5 through 8, use the `bool()` method to print 4 different data types that evaluate to `False`.

# Needed Output

True
True
True
True
False
False
False
False
'''

print(bool(1))  # True
print(bool("Hello"))  # True
print(bool([1, 2, 3]))  # True
print(bool({"key": "value"}))  # True
print(bool(0))  # False
print(bool(""))  # False
print(bool([]))  # False
print(bool({}))  # False
print("#"*100)

'''
Task_44
Create 3 variables representing programming skills you possess, with their values being the percentage of your 
proficiency in each (all values must be above 50%). In a single line, use Boolean operators to verify that your 
proficiency level for all these skills is greater than 50%.
Do not use an `if` statement; the result should be `True`.

html = 80
css = 60
javascript = 70

# Needed Output

True
'''
python = 75
java = 85
sql = 90
print(python > 50 and java > 50 and sql > 50)
print("#"*100)

'''
Task_45
Create a variable named `num_one` with a value of 10.
Create a variable named `num_two` with a value of 20.
Create a third variable named `num` with a value of 20.
In the first line, print the result of checking whether `num` is greater than exactly one of the other two variables 
(but not both). In the second line, print the result of checking whether `num` is greater than both of the other variables.

num_one = 10
num_two = 20
num = 20

# Needed Output

True
False
'''
num_one = 10
num_two = 20
num = 20
print(num > (num_one) ^ (num > num_two))  # Using XOR to check if num is greater than exactly one of the other two
print(num > num_one and num > num_two)
print("#"*100)

'''
Task_46
This assignment will help you improve your skills in nesting methods, separating calculations, and using parentheses 
correctly and systematically.

Create a variable named `num_one` and assign it a value. It is the number 10.
Create a variable named `num_two` with a value of 20.
Store the sum of the two variables in a new variable named `result` and print it on the first line.
On the second line, calculate the result of raising the number to the power of 3 (exponent 3).
On the third line, find the remainder of the division of the number obtained from the previous step by 26,000.
On the fourth line, print the result of dividing the number obtained from the previous step by 5.
Ensure that the resulting number is a `float` to verify that you have reached the correct solution.
On the fifth line, print the type of the value after converting it to a `string` to confirm that it is indeed a `string`.

num_one = 10
num_two = 20

# Needed Output

30
27000
1000
200.0
<class 'str'>
'''
num_one = 10
num_two = 20
result = num_one + num_two
print(result)
result_power = result ** 3
print(result_power)
remainder = result_power % 26000
print(remainder)
division_result = remainder / 5
print(float(division_result))
string_result = str(division_result)
print(type(string_result))  
print("#"*100)