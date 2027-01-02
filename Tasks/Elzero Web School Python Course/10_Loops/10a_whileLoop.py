'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/loop-while-training
'''

'''
Task_55
Create a variable named `num` that takes a number as input from the user.
Ensure that the input is an integer (`int`) and greater than 0; if it is not, print a message stating this.
Once the number is entered, print all integers smaller than it, in descending order, down to 1.
Do not print the input number itself, and do not print 0.
If any of the numbers in the sequence is 6, skip it (do not print it).
After printing the numbers, display a message confirming that the process is complete, and include the total
count of numbers printed.

# Input
num = 0

# Needed Output
"Number 0 Is Not Larger Than 0"

# Input
num = 10

# Needed Output
9
8
7
5
4
3
2
1
"8 Numbers Printed Successfully." 
'''
# num = int(input("Enter a number: ").strip())
# if num > 0:
#     count = 0
#     for i in range(num - 1, 0, -1):
#         if i == 6:
#             continue
#         print(i)
#         count += 1
#     print(f"{count} Numbers Printed Successfully.")
# else:
#     print(f"Number {num} Is Not Larger Than 0")
# print("#"*100)

'''
Task_56
Create a list containing five of your friends' names. Ensure that at least two of these names are written in 
lowercase, while the rest begin with an uppercase letter.
Use a `while` loop to print all the names, while skipping those that begin with a lowercase letter.
Print the count of the names that were skipped; this must be done programmatically, not manually.

# Input
friends = ["Mohamed", "Shady", "ahmed", "eman", "Sherif"]

# Needed Output
"Mohamed"
"Shady"
"Sherif"
"Friends Printed And Ignored Names Count Is 2"
'''

# friends = ["Mohamed", "Shady", "ahmed", "eman", "Sherif"]
# count = 0
# for friend in friends:
#     if friend[0].islower():
#         count += 1
#         continue
#     print(friend)
# print(f"Friends Printed And Ignored Names Count Is {count}")
# print("#"*100)

'''
Task_57
Write a single line of code to print the entire contents of the list.
Do not modify any other part of the code.

# Code
skills = ["HTML", "CSS", "JavaScript", "PHP", "Python"]

while skills:

# Type The Code Here in One Line

# Needed Output
"HTML"
"CSS"
"JavaScript"
"PHP"
"Python"
'''

# skills = ["HTML", "CSS", "JavaScript", "PHP", "Python"]
# while skills:
#     print(skills.pop(0))
# print("#"*100)

'''
Task_58
Create an empty list to store your friends' names and assign it to a variable named `my_friends`.
Set the maximum number of friends that can be added to the list to 4.
Use an `input` prompt to ask for the name of the person you wish to add to the list.
If the name consists entirely of uppercase letters, reject the entry and display a message stating that the name 
is invalid.
If the name consists entirely of lowercase letters, convert only the first letter to uppercase and then add it 
to the list.
After adding the name, print a message indicating that the first letter has been converted to uppercase.
The person's name must be included in the confirmation message.
In the event that a user enters a name... If the first letter is not capitalized, capitalize it; then, add the name 
to the list and print a confirmation message.
If a name is added and there is still space remaining in the list, display the input prompt again to allow for 
another name to be added, continuing until the list is full.
With each addition, display a message indicating how many spots remain in the list before it becomes full.
For every name added, ensure that any leading or trailing whitespace is removed.

# Input
name = "OSAMA"

# Needed Output
"Invalid Name"

# Input
name = "osama"

# Needed Output
"Friend osama Added => 1st Letter Become Capital"
"Names Left in List Is 3"

# Input
name = "Ahmed"

# Needed Output
"Friend Ahmed Added"
"Names Left in List Is 2"
'''

# my_friends = []
# max_friends = 4

# while len(my_friends) < max_friends:
#     name = input("Enter your friend's name: ").strip()

#     if not name:
#         print("Name cannot be empty")
#         continue

#     if name.isupper():
#         print("Invalid Name")
#         continue

#     if not name[0].isupper():
#         name = name[0].upper() + name[1:]
#         my_friends.append(name)
#         print(f"{name} added. First letter was converted to uppercase.")
#     else:
#         my_friends.append(name)
#         print(f"{name} added.")

#     print(f"Spots remaining: {max_friends - len(my_friends)}")

# print(my_friends)
# print("#"*100)

