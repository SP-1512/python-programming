# Let us create variables for storing people's data. In Python, the interpreter determines the datatype automatically based on the data assigned to the variable.

# Data like text is stored in a String

# Age is stored in an Integer, which stores whole numbers without any floating point

# Height is stored in a Float, since it can have decimal values

# student_status is a Boolean. Boolean stores only True or False

name = "Sriram"
age = 19
height = 5.11
college_name = "Aditya University"
student_status = True

# Always name the variables based on their purpose so that we can easily understand and remember them

print(f"{name} is {age} years old, and studying in {college_name} and his height is {height}")

print("Let us print the datatypes of the variables used:")
print(f"Data type of Name {type(name)}")
print(f"Data type of Age {type(age)}")
print(f"Data type of Height {type(height)}")
print(f"Data type of college_name {type(college_name)}")
print(f"Data type of student_status {type(student_status)}")

# We can easily change the data stored in a variable in Python

# Reassigning variable age

print(age)
age = 75
print(age)

# Reassigning variable height

print(height)
height = "5 feet, 11 inches"
print(height)

# We can assign multiple variables at a time

a, b, c = 10, 12, 10 * 2
print(f"a = {a}, b = {b}, c = {c}")

# We need to assign variable names properly. We can use letters (uppercase and lowercase), numbers, and underscores. A variable name cannot start with a number.

# Python is case-sensitive (name, Name, and NAME are treated as different variable names)