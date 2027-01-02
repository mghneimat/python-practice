'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/loop-for-training
'''

'''
Task_58
You have a list of numbers.
Iterate through the list to extract numbers that are divisible by 5 (resulting in an integer).
Automatically print the sequence number (rank) before each of these numbers.
Print the numbers in descending order (from largest to smallest).
Print a message indicating that the loop has finished successfully.

# Input
my_nums = [15, 81, 5, 17, 20, 21, 13]

# Needed Output
"1 => 20"
"2 => 15"
"3 => 5"
"All Numbers Printed"
'''

# my_nums = [15, 81, 5, 17, 20, 21, 13]
# new_nums = []

# for num in my_nums:
#     if num % 5 == 0:
#         new_nums.append(num)
#     else:
#         continue
# new_nums.sort(reverse=True)

# for num in new_nums:
#     print(f"{new_nums.index(num)+1} => {num}")
# print("#"*100)

'''
Task_59
Create a loop that prints numbers from 1 to 20.
If a number is less than 10, add a zero before it.
Exclude the numbers 6, 8, and 12.
Print a message indicating that the loop has finished successfully.

# Needed Output
"01"
"02"
"03"
"04"
"05"
"07"
"09"
"10"
"11"
"13"
"14"
"15"
"16"
"17"
"18"
"19"
"20"
"All Numbers Printed"
'''

# for number in range(1, 21):
#     if number < 10:
#         if number == 6:
#             continue
#         elif number == 8:
#             continue
#         print(str(number).zfill(2))
#     elif number == 12:
#         continue
#     else: 
#         print(number)
# print("All Numbers Printed")
# print("#"*100)

'''
Task_60
You have a dictionary containing your academic subjects and the rank (grade) you achieved in each.
Each rank corresponds to a specific number of points:
'A' equals 100, 'B' equals 80, and 'C' equals 40.
Use what you have learned previously to produce the following result, without modifying the original dictionary.
Print the total sum of points after the loop has finished.

# Input
my_ranks = {
'Math': 'A',
"Science": 'B',
'Drawing': 'A',
'Sports': 'C'
}

# Needed Output
"My Rank in Math Is A And This Equal 100 Points"
"My Rank in Science Is B And This Equal 80 Points"
"My Rank in Drawing Is A And This Equal 100 Points"
"My Rank in Sports Is C And This Equal 40 Points"
"Total Points Is 320"
'''

# my_ranks = {
# 'Math': 'A',
# "Science": 'B',
# 'Drawing': 'A',
# 'Sports': 'C'
# }

# grades = {
#     "A": 100,
#     "B": 80,
#     "C": 40
# }

# sum = 0
# for subject, rank in my_ranks.items():
#     print(f"My Rank in {subject} Is {rank} And This Equal {grades[rank]} Points")
#     sum += grades[rank]
# print(f"Total Points Is {sum}")
# print("#"*100)

'''
Task_61
You have a dictionary containing student names, with each student having a set of subjects and their corresponding 
grades.
Each grade (rank) corresponds to a specific number of points:
'A' equals 100, 'B' equals 80, 'C' equals 40, and 'D' equals 20.
Use what you have learned previously to produce the following output, without modifying the original dictionary.
You must print the output exactly as shown, including all symbols and formatting.
Provide the solution twice: once using a standard approach, and once using the `items()` method.

# Input
students = {
"Ahmed": {
"Math": "A",
"Science": "D",
"Draw": "B",
"Sports": "C",
"Thinking": "A"
},
"Sayed": {
"Math": "B",
"Science": "B",
"Draw": "B",
"Sports": "D",
"Thinking": "A"
},
"Mahmoud": {
"Math": "D",
"Science": "A",
"Draw": "A",
"Sports": "B",
"Thinking": "B"
}
}

# Needed Output
"------------------------------"
"-- Student Name => Ahmed"
"------------------------------"
"- Math => 100 Points"
"- Science => 20 Points"
"- Draw => 80 Points"
"- Sports => 40 Points"
"- Thinking => 100 Points"
"Total Points For Ahmed Is 340"
"--------------------------"
"--Student Name => Sayed"
"--------------------------"
"-Math => 80 Points"
"-Science => 80 Points"
"-Draw => 80 Points"
"-Sports => 20 Points"
"-Thinking => 100 Points"
"Total Points For Sayed Is 360"
"--------------------------"
"--Student Name => Mahmoud"
"--------------------------"
"-Math => 20 Points"
"-Science => 100 Points"
"-Draw => 100 Points"
"-Sports => 80 Points"
"-Thinking => 80 Points"
"Total Points For Mahmoud Is 380"
'''

# students = {
# "Ahmed": {
# "Math": "A",
# "Science": "D",
# "Draw": "B",
# "Sports": "C",
# "Thinking": "A"
# },
# "Sayed": {
# "Math": "B",
# "Science": "B",
# "Draw": "B",
# "Sports": "D",
# "Thinking": "A"
# },
# "Mahmoud": {
# "Math": "D",
# "Science": "A",
# "Draw": "A",
# "Sports": "B",
# "Thinking": "B"
# }
# }

# grades = {
#     "A": 100,
#     "B": 80,
#     "C": 40,
#     "D": 20
# }

# for student in students:
#     sum = 0
#     print("-"*30)
#     print(f"-- Student Name => {student}")
#     print("-"*30)
#     for subject, grade in students[student].items():
#         print(f"-{subject} => {grades[grade]} Points")
#         sum += grades[grade]
#     print(f"Total Points For {student} Is {sum}")
