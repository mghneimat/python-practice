'''
Introduction to Python and Variables Tasks
Ref: https://elzero.org/courses/python/assignments/introduction-and-variables
'''

'''
###################################################################################################################
Task_01
Create a new file to begin writing your code. At the top of the file, 
add a multi-line comment describing the file—you can include whatever you like; thats perfectly fine.
'''
# In Terminal: 

# touch my_first_file.py >> to create a new file in the current directory.
# code my_first_file.py >> vs code will open the file and then you can write your code in it.
# python my_first_file.py >> to run the file and see the output in terminal.  

'''
###################################################################################################################
Task_02
Create three variables—containing your name, age, and country—of the type String.
'''
name = 'Momen'
age = 29
country = 'Jordan'

'''
###################################################################################################################
Task_03
Print the values stored in the aforementioned variables, each on a separate line, preceded by a label that 
identifies the variable, as shown in the following output format:

"Name: Osama"
"Age: 38"
"Country: Egypt"
'''

print(f"Name: {name}\nAge: {age}\nCountry: {country}")

'''
###################################################################################################################
Task_04
Concatenate the variables with some words to produce the message shown in the following output:

"Hello, My Name Is Osama And Iam 38 Years Old and I Live in Egypt."
'''

print(f"Hello, My Name Is {name} And Iam {age} Years Old and I Live in {country}.")

'''
###################################################################################################################
Task_05
Print the type of each variable we created on a separate line, so that the following output is displayed:

<class 'str'>
<class 'int'>
<class 'str'>
'''

print(f"{type(name)}\n{type(age)}\n{type(country)}")