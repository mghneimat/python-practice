'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/list-methods
'''

'''
Task_24
Create a list containing the names of your friends (at least 5 names). 
In the first and second lines, print the name of the first friend in the list using two different methods. 
Then, in the third and fourth lines, print the name of the last friend in the list using two different methods.

friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]

# Needed Output
# "Osama" => Method One
# "Osama" => Method Two
# "Mahmoud" => Method One
# "Mahmoud" => Method Two
'''

friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]
print(f"\"{friends[0]}\" => Method One")
print(f"\"{friends[-5]}\" => Method Two")
print(f"\"{friends[-1]}\" => Method One")
print(f"\"{friends[4]}\" => Method Two")
print("#"*100)

'''
Task_25
Using the list above, print the names at odd-indexed positions in the first line, and print the names at even-indexed 
positions in the second line.

friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]

# Needed Output
# "Osama", "Sayed", "Mahmoud"
# "Ahmed", "Ali"
'''
friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]
print(f"\"{friends[::2]}\"")
print(f"\"{friends[1::2]}\"")
print("#"*100)

'''
Task_26
Print the names at indices 2, 3, and 4 in the first line, and then print the last name and the one preceding it in the 
second line. Note that the code must still work correctly even if the number of elements in the list is changed.

friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]

# Needed Output
# "Ahmed", "Sayed", "Ali",
# "Ali", "Mahmoud"
'''
firends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]
print(f"\"{friends[1:4]}\"")
print(f"\"{friends[len(friends)-2:len(friends)]}\"")
print("#"*100)

'''
Task_27
Update the last two names in the list to "Elzero".

friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]

# Needed Output
# ["Osama", "Ahmed", "Sayed", "Elzero", "Elzero"]
'''
friends[len(friends)-2:len(friends)] = ["Elzero", "Elzero"]
print(friends)
print("#"*100)

'''
Task_28
Add a friend's name to the beginning of the list, then add another name to the end of the list.

friends = ["Osama", "Ahmed", "Sayed"]

# Needed Output
# ["Nasser", "Osama", "Ahmed", "Sayed"]
# ["Nasser", "Osama", "Ahmed", "Sayed", "Salem"]
'''
friends = ["Osama", "Ahmed", "Sayed"]
print(friends)
friends.insert(0, "Nasser")
print(friends)
friends.append("Salem")
print(friends)
print("#"*100)

'''
Task_29
Remove the first two names from the list, then, on a separate line, remove the last name from the list.

friends = ["Nasser", "Osama", "Ahmed", "Sayed", "Salem"]

# Needed Output
# ["Ahmed", "Sayed", "Salem"]
# ["Ahmed", "Sayed"]
'''
friends = ["Nasser", "Osama", "Ahmed", "Sayed", "Salem"]
print(friends)
friends.pop(0)
friends.pop(0)
print(friends)
friends.pop(-1)
print(friends)
print("#"*100)

'''
Task_30
Create two additional lists containing more friends, then merge them into the first list to produce a final list that 
includes all the friends.

friends = ["Ahmed", "Sayed"]
employees = ["Samah", "Eman"]
school = ["Ramy", "Shady"]

# Needed Output
# ["Ahmed", "Sayed", "Samah", "Eman", "Ramy", "Shady"]
'''

friends = ["Ahmed", "Sayed"]
employees = ["Samah", "Eman"]
school = ["Ramy", "Shady"]
print(f"first List: {friends}\nSecond List: {employees}\nThird List: {school}")
friends.extend(employees)
friends.extend(school)
print(f"final List: {friends}")
print("#"*100)

'''
Task_31
Sort the names in the list—first from A to Z, and then from Z to A.

friends = ["Ahmed", "Sayed", "Samah", "Eman", "Ramy", "Shady"]

# Needed Output
# ['Ahmed', 'Eman', 'Ramy', 'Samah', 'Sayed', 'Shady']
# ['Shady', 'Sayed', 'Samah', 'Ramy', 'Eman', 'Ahmed']
'''
print(f"Original List: {friends}")
friends.sort()
print(f"Sorted List A-Z: {friends}")
friends.sort(reverse=True)
print(f"Sorted List Z-A: {friends}")
print("#"*100)

'''
Task_32
Calculate the number of friends in the list.

friends = ["Ahmed", "Sayed", "Samah", "Eman", "Ramy", "Shady"]

# Needed Output
# 6
'''
friends = ["Ahmed", "Sayed", "Samah", "Eman", "Ramy", "Shady"]
print(f"Number of friends: {len(friends)}")
print("#"*100)

'''
Task_33
Create a list containing popular programming languages, with a sublist inside it containing the names of popular 
frameworks.

Then, on the first line, print the name of the first framework in the sublist.

On the second line, print the name of the last framework in the sublist.

Keep in mind that the sublist may grow, but it will always remain the last element in the main list.

technologies = ["Html", "CSS", "JS", "Python", ["Django", "Flask", "Web"]]

# Needed Output
# Django
# Web
'''
technologies = ["Html", "CSS", "JS", "Python", ["Django", "Flask", "Web"]]
print(technologies[len(technologies)-1][0])
print(technologies[len(technologies)-1][-1])
print("#"*100)