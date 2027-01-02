'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/tuples-methods
'''

'''
Task_34
Create a tuple containing a single element—your name—without using parentheses `()`. 
Print the single element on the first line, and on the second line, print its type to verify that it is indeed a tuple.

# Needed Output

# "Osama"
# <class 'tuple'>
'''
name = "Momen",
print(name[0])
print(type(name))
print("#"*100)

'''
Task_35
Create a tuple containing the names of 3 of your friends, with "Osama" as the first name.
Use your knowledge and what you have learned previously to change the first name from "Osama" to "Elzero".
Print the contents of the tuple on the first line.
Print its type to confirm that it is a tuple and not another data type.
On the third line, print the number of elements within the tuple.

friends = ("Osama", "Ahmed", "Sayed")

# Needed Output

# ("Elzero", "Ahmed", "Sayed")
# <class 'tuple'>
# 3 Elements
'''
friends = ("Osama", "Ahmed", "Sayed")
friends = list(friends)
friends[0] = "Elzero"
friends = tuple(friends)
print(friends)
print(type(friends))
print(f"{len(friends)} Elements")
print("#"*100)

'''
Task_36
Create a tuple containing the numbers 1 through 3.
Create a tuple containing the letters A through C.
Concatenate them into a new tuple and print its contents on the first line.
On the second line, calculate the number of elements within the new tuple.

nums = (1, 2, 3)
letters = ("A", "B", "C")

# Needed Output

# nums_and_letters_one = (1, 2, 3, "A", "B", "C")
# 6 Elements
'''
numbers = (1, 2, 3)
print(numbers)
letters = ("A", "B", "C")
print(letters)
collection = numbers + letters
print(f"nums_and_letters_one = {collection}")
print(f"{len(collection)} Elements")
print("#"*100)

'''
Task_37
Create a tuple containing 4 elements of any data type you choose.
Destructure the tuple, assigning the first value to variable `a`, the second value to variable `b`, and the fourth 
value to variable `c`. Print the variables `a`, `b`, and `c`. A different line
Ensure that you perform the destructuring in just a single line.

my_tuple = (1, 2, 3, 4)

# Needed Output

# 1
# 2
# 4
'''
my_tuple = (1, 2, 3, 4)
a, b, _, c = my_tuple
print(a)
print(b)
print(c)    
print("#"*100)

