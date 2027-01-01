'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/set-dictionary-methods
'''

'''
Task_38
Create a list containing the following numbers: 1, 2, 3, 3, 4, 5, 1.
Create a variable named `unique_list` and store only the unique values from the aforementioned list. 
On the first line, print the contents of `unique_list` and ensure it contains only the unique numbers.
On the second line, print the type of `unique_list` and ensure the data type is `list`.
On the third line, print `unique_list` excluding the last element.

my_list = [1, 2, 3, 3, 4, 5, 1]
# Needed Output

# 1, 2, 3, 4, 5
# <class 'list'>
# 1, 2, 3, 4
'''
my_list = [1, 2, 3, 3, 4, 5, 1]
unique_list = list(set(my_list))
print(unique_list)
print(type(unique_list))
print(unique_list[:-1])
print("#"*100)

'''
Task_39
Create a new set containing the numbers 1, 2, and 3.
Create a new set containing the letters A, B, and C.
Merge the first and second sets using three different methods, printing the result of each method on a separate line.

nums = {1, 2, 3}
letters = {"A", "B", "C"}

# Needed Output

# {1, 2, 3, "A", "B", "C"}
# {1, 2, 3, "A", "B", "C"}
# {1, 2, 3, "A", "B", "C"}
'''
nums = {1, 2, 3}
letters = {"A", "B", "C"}

# Method 1: Using union()
merged_set1 = nums.union(letters)
print(merged_set1)

# Method 2: Using the | operator
merged_set2 = nums | letters
print(merged_set2)

# Method 3: Using the update() method
merged_set3 = nums.copy()
merged_set3.update(letters)
print(merged_set3)

print("#"*100)


'''
Task_40
Create a set containing the elements 1, 2, and 3.
On the first line, print the contents of the set.
Clear the entire set in a single line, then print its contents on the second line to verify that it is completely empty.
Add the elements "A" and "B" to this set, then print its contents on the third line.
Attempt to remove the element "C" (which is not in the set); ensure that no error occurs when trying to remove an element 
that does not exist.

my_set = {1, 2, 3}
letters = {"A", "B", "C"}

# Needed Output

# {1, 2, 3}
# set()
# {"A", "B"}
'''
my_set = {1, 2, 3}
letters = {"A", "B", "C"}

print(my_set)
my_set.clear()
print(my_set)
my_set.update(("A", "B"))
my_set = set(sorted(my_set))
print(my_set)
my_set.discard("C")  # Using discard to avoid KeyError if "C" is not present
print("#"*100)

'''
Task_41
Create a set containing the elements 1, 2, 3.
Create a second set containing 1, 2, 3, 4, 5, 6.
Check whether all the contents of the first set are present in the second set.

set_one = {1, 2, 3}
set_two = {1, 2, 3, 4, 5, 6}

# Needed Output

True
'''
set_one = {1, 2, 3}
set_two = {1, 2, 3, 4, 5, 6}
print(set_one.issubset(set_two))
print("#"*100)

'''
Task_42
Create a dictionary containing three programming skills along with the percentage representing your proficiency level in each.
Without using a loop, print each skill on a separate line, followed by its corresponding proficiency percentage.
Add a new skill to the dictionary along with its percentage, then print it on the fifth line.

# Create Dictionary Here

# Needed Output

"HTML Progress Is 90%"
"CSS Progress Is 80%"
"Python Progress Is 30%"
"AI Progress Is 20%"
'''

skills = {
    "HTML": 90,
    "CSS": 80,
    "Python": 30
}
print(f"HTML Progress Is {skills['HTML']}%")
print(f"CSS Progress Is {skills['CSS']}%")
print(f"Python Progress Is {skills['Python']}%")    
skills["AI"] = 20
print(f"AI Progress Is {skills['AI']}%")
print("#"*100)
