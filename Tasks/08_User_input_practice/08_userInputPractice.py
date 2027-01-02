'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/user-input-practice
'''

'''
Task_47
Create a variable named `name` that stores a user's input (a person's name).
Ensure that any spaces before or after the name are removed.
Ensure that the name is formatted so that the first letter is capitalized and all other letters are lowercase.
Print the name along with a welcome message.

# Input
"     osAmA   "

# Needed Output

"Hello Osama, Happy To See You Here."
'''
# name = input("Enter your name: ").strip().capitalize()
# print(f"Hello {name}, Happy To See You Here.")
# print("#"*100)

'''
Task_48
Create a variable named `age` that stores a user's input (a person's age).
Ensure that the input is treated as an integer, not a string.
If the age is less than 16, print a message stating that the site contains articles unsuitable for those under 16.
If the age is 16 or older, print a welcome message that includes the age and states that the site is suitable for 
the person.

# Inputs

16 # Input One
24 # Input Two

# Needed Output

"Hello Your Age Is Under 16, Some Articles are Not Suitable For You" # If Age < 16
"Hello Your Age Is {Age_Value_If_Larger_Than_16}, All Articles are Suitable For You" # If Age Is 16+
'''
# age = int(input("Enter your age: "))
# if age <= 16:
#     print("Hello Your Age Is Under 16, Some Articles are Not Suitable For You")
# else:
#     print(f"Hello Your Age Is {age}, All Articles are Suitable For You")
# print("#"*100)

'''
Task_49
Create two variables, `first_name` and `second_name`, to store a user's first and second names.
Ensure that any spaces before or after both the first and second names are removed.
Ensure that both the first and second names are formatted so that the first letter of each is capitalized and the rest are lowercase.
Print a welcome message that includes the first name and only the first letter of the second name.

# Inputs

"Osama" # First Name
"Mohamed" # Second Name

# Needed Output

"Hello {First_Name} {First_Letter_From_Second_Name}." # Example "Osama M."
'''
# first_name = input("Enter your first name: ").strip().capitalize()
# second_name = input("Enter your second name: ").strip().capitalize()
# print(f"Hello {first_name} {second_name[0]}.")
# print("#"*100)

'''
Task_50
Create a variable named `email` that stores a user's email address input.
Ensure that any leading or trailing spaces are removed from the email address.
Ensure that all characters are converted to lowercase.
On the first line, print a message containing only the part of the email address before the "@" symbol, with the first 
letter capitalized.
On the second line, print a message containing only the email service provider (the part between the "@" symbol and 
the dot).
On the third line, print the top-level domain (the part following the dot).

# Inputs

"Osama@Nn.Sa" # Email

# Needed Output

"Your Name Is Osama"
"Email Service Provider Is nn"
"Top Level Domain Is sa"
'''
email = input("Enter your email address: ").strip().lower()
print(f"Your Name Is {email.split('@')[0].capitalize()}")
print(f"Email Service Provider Is {email.split('@')[1].split('.')[0]}")
print(f"Top Level Domain Is {email.split('.')[-1]}")
print(type(email.split('.')))
print("#"*100)