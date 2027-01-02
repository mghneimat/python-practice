'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/control-flow
'''

'''
Task_51
Create two variables, `num1` and `num2`, which take user input for the first and second numbers.
Create a third variable, `operation`, which takes user input for the type of mathematical operation.
Ensure that the number variables are integers and that there are no leading or trailing spaces.
Ensure that the `operation` variable has no leading or trailing spaces.
Retrieve the first number, the second number, and the operation from the inputs, then perform the calculation based 
on the provided numbers and the operation (i.e., +, -, *, /, or %).

# Inputs

num1 = 20
num2 = 40
operation = "+" Or "-" Or "*" Or "/" Or "%"

# Needed Output

# [num1 20] [operation +] [num2]
# Example One 20 + 40 = 60
# Example Two 20 * 40 = 800
'''
# num = int(input("Enter the first number: ").strip())
# num2 = int(input("Enter the second number: ").strip())
# operation = input("Enter the operation (+, -, *, /, %): ").strip()

# print(f"[{num}] [operation {operation}] [{num2}]")

# if operation == "+":
#     print(f"{num} + {num2} = {num + num2}")
# elif operation == "-":
#     print(f"{num} - {num2} = {num - num2}")
# elif operation == "*":         
#     print(f"{num} * {num2} = {num * num2}")
# elif operation == "/":
#     print(f"{num} / {num2} = {num / num2}")
# elif operation == "%":
#     print(f"{num} % {num2} = {num % num2}")
# print("#"*100)

'''
Task_52
Create a variable for a person's age and set its value to 17.
Write a concise conditional statement (if-condition) in a single line using a ternary conditional operator.
If the age is greater than 16, display a message stating that the application is suitable for the user; otherwise, 
display a message stating that it is not suitable.

age = 17

# Needed Output

"App Is Suitable For You" # If Age Larger Than 16
"App Is Not Suitable For You" # If Age Smaller Than 16
'''
# age = 17
# print("App Is Suitable For You") if age > 16 else print("App Is Not Suitable For You")
# print("#"*100)


'''
Task_53
Create an input that accepts a person's age.
Ensure that the input is an integer.
Print the age in terms of months, weeks, days, hours, minutes, and seconds.
Print each unit of time on a separate line.
Ensure that the age is greater than 10 and less than 100; if it is not, print an appropriate message. 
A message indicating that the age is out of range.

# Input Example 38

# Needed Output
"Your Age In Months Is 456 Months" # Months Example
"Your Age In Weeks Is 1824 Weeks" # Weeks Example
'''
# age = int(input("Enter your age: "))
# if 10 < age < 100:
#     print(f"Your Age In Months Is {age * 12} Months")
#     print(f"Your Age In Weeks Is {age * 52} Weeks")
#     print(f"Your Age In Days Is {age * 365} Days")
#     print(f"Your Age In Hours Is {age * 365 * 24} Hours")
#     print(f"Your Age In Minutes Is {age * 365 * 24 * 60} Minutes")
#     print(f"Your Age In Seconds Is {age * 365 * 24 * 60 * 60} Seconds")
# else:
#     print("Your Age Is Out Of Range")
# print("#"*100)

'''
Task_54
You have a list containing the names of both Arab and non-Arab countries.
You have a discount value stored in a variable named `discount`.
Create an `input` field to capture the user's country name and store it in a variable named `country`.
Ensure that the country name starts with a capital letter and has no leading or trailing spaces.
Check if the country exists in the list of countries.
If it exists, print a message stating that a discount applies, then calculate the discounted price.
If it does not exist in the list, print a message stating that no discount applies and display the original price.
Test the code by entering both a country that is in the list and one that is not, to verify your solution.

# Input Example One "Egypt"
# Input Example Two "Ghana"

country = input("Input Your Country")
countries = ["Egypt", "Palestine", "Syria", "Yemen", "KSA", "USA", "Bahrain", "England"]
price = 100
discount = 30

# Needed Output
"Your Country Eligible For Discount And The Price After Discount Is $70" # Egypt Example
"Your Country Not Eligible For Discount And The Price Is $100" # Ghana Example
'''
# country = input("Input Your Country: ").strip().capitalize()
# countries = ["Egypt", "Palestine", "Syria", "Yemen", "KSA", "USA", "Bahrain", "England"]
# price = 100
# discount = 30   

# if country in countries:
#     discounted_price = price - discount
#     print(f"Your Country Eligible For Discount And The Price After Discount Is ${discounted_price}")
# else:
#     print(f"Your Country Not Eligible For Discount And The Price Is ${price}")
# print("#"*100)