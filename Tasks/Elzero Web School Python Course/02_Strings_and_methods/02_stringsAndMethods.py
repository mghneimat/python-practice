'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/strings-and-methods
'''

'''
Task_06
Create three variables representing your name, age, and country. Then, print the following message by 
concatenating these variables with the specified symbols and words. The final output must match the 
provided message exactly, including all symbols, their order, and the spacing.

"Hello 'Osama', How You Doing \\ """ Your Age Is "38"" + And Your Country Is: Egypt
'''

name, age, country = "Momen", 29, "Jordan"

print("\"Hello \'" + name + "\', How You Doing \\\\ \"\"\" Your Age Is \"" + str(age) + "\"\" + And Your Country Is: " + country)
print("#"*100)

'''
Task_07
Print the same message as in the previous assignment, but spread it across multiple lines. Refer to the 
required output below:

"Hello 'Osama', How You Doing \\
""" Your Age Is "38"" +
And Your Country Is: Egypt
'''

print("\"Hello \'" + name + "\', How You Doing \\\\\n \"\"\" Your Age Is \"" + str(age) + "\"\" +\n And Your Country Is: " + country)
print("#"*100)

'''
Task_08
Create a variable named `name` and assign it the value "Elzero". Using indexing and slicing, extract the second 
letter (for the first line), the third letter (for the second line), and the last letter (for the third line). 
The extraction must be dynamic, meaning it should still work if the value of the variable changes. See the 
example below:

name = 'Elzero'

# Needed Output
# Second Letter Is "l"
# Third Letter Is "z"
# Last Letter Is "o"
'''

name = 'Elzero'
print(f"Second Letter Is \"{name[1]}\"\nThird Letter Is \"{name[2]}\"\nLast Letter Is \"{name[-1]}\"")
print("#"*100)
'''

Task_09
Building on the previous assignment:

This time, extract multiple characters instead of just one.
Write the code to produce the output shown in the following example:

name = 'Elzero'

# Needed Output
# "lze"
# "Ezr"
# "rzE"
'''

print(f"\"{name[1:4]}\"\n\"{name[::2]}\"\n\"{name[-2::-2]}\"")
print("#"*100)

'''
Task_10
Remove the extra symbols from the string so that only the word remains. See the example below:

name = "#@#@Elzero#@#@"

# Needed Output
# Elzero
'''

name = "#@#@Elzero#@#@"
print(name.strip("#@"))
print("#"*100)

'''
Task_11
Create a variable of type `String` containing any number you choose. Ensure that zeros are added before the 
number so that the total length is 4 digits. For example, 20 should become `0020`, 199 should become `0199`, 
and 1200 should remain `1200`.

See the expected output in the example below:

num = "9"
num = "15"
num = "130"
num = "950"
num = "1500"

# Needed Output
# 0009
# 0015
# 0130
# 0950
# 1500
'''

num1, num2, num3, num4, num5 = "9", "15", "130", "950", "1500"

print(f"{num1.zfill(4)}\n{num2.zfill(4)}\n{num3.zfill(4)}\n{num4.zfill(4)}\n{num5.zfill(4)}")
print("#"*100)

'''
Task_12
Add `@` symbols before any given `String`, ensuring the total length does not exceed 20 characters. 
See the example to understand the concept:

name_one = "Osama"
name_two = "Osama_Elzero"

# Needed Output
# @@@@@@@@@@@@@@@Osama
# @@@@@@@@Osama_Elzero
'''

name_one, name_two = "Osama", "Osama_Elzero"
print(f"{name_one.rjust(20, '@')}\n{name_two.rjust(20, '@')}")
print("#"*100)

'''
Task_13
Convert uppercase letters to lowercase and vice versa. See the example to understand the concept:

name_one = "OSamA"
name_two = "osaMA"

# Needed Output
# osAMa
# OSAma
'''

name_one, name_two = "OSamA", "osaMA"
print(f"{name_one.swapcase()}\n{name_two.swapcase()}")
print("#"*100)

'''
Task_14
Count how many times the word "Love" appears in a given `String`. See the example to understand:

msg = "I Love Python And Although Love Elzero Web School"

# Needed Output
# 2
'''

msg = "I Love Python And Although Love Elzero Web School"
print(msg.count("Love"))
print("#"*100)

'''
Task_15
Print the position of the character 'z' in the word "Elzero". See the example to understand the requirement:

name = "Elzero"

# Needed Output
# 2
'''

name = "Elzero"
print(name.index("z"))
print("#"*100)

'''
Task_16
Replace the term "<3" with the word "Love"—but only once—within the provided sentence. See the example:

msg = "I <3 Python And Although <3 Elzero Web School"

# Needed Output
# I Love Python And Although <3 Elzero Web School
'''

msg = "I <3 Python And Although <3 Elzero Web School"
print(msg.replace("<3", "Love", 1))
print("#"*100)

'''
Task_17
Replace the term "<3" with the word "Love" throughout the entire provided sentence. See the example:

msg = "I <3 Python And Although <3 Elzero Web School"

# Needed Output
# I Love Python And Although Love Elzero Web School
'''

msg = "I <3 Python And Although <3 Elzero Web School"
print(msg.replace("<3", "Love"))
print("#"*100)

'''
Task_18
Create three variables to store your name, age, and country. Ensure that the age is an integer (not a string). Then, print the following message 
using the modern f-string formatting method (f""). See the example:

name = "Osama"
age = 38
country = "Egypt"

# Needed Output Using f""
# My Name Is Osama, And My Age Is 38, And My Country Is Egypt
'''

print(f"My Name Is {name}, And My Age Is {age}, And My Country Is {country}")
print("#"*100)