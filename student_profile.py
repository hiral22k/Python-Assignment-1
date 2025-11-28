# Task 1 : Setup & Introduction

# Name : Hiral
# Roll no : 2501227004
# course : BCA
# Semester : 1st
# subject : Problem solving with python
# Assignment : unit 1 mini project
# title : Student profile console app
# Date : 09-11-2025
 
# Task 2 : input and variable 
print("THIS IS INPUT AND VARIABLES DEMONSTRATON")

n = int(input("Enter number of students information you want to enter : "))

for i in range(n):
    name= str(input("Enter your full name : "))
    Roll_no = int(input ("Enter your roll number : "))
    program = str(input("Enter your program name : "))
    university_name = str(input("Enter your university name : "))
    city_name = str(input("Enter your city name : "))
    age = int(input("Enter your age : "))
    hobby = str(input("Enter your hobbies : "))

# Task 3 : operator demonstration
print(" THIS IS OPERATOR DEMONSTRATION ")

num1 = int(input("Enter 1st number : "))
num2= int(input("Enter 2nd number : "))
str1 = (input("Enter a 1st string : "))
str2 = (input("Enter a 2nd string : "))

def Arithematic_Operator(x,y):
    print(f"using Arithematic Operator : (x + y) x = {x} and y = {y} => {x+y}")
    return (f"using Arithematic Operator : (x + y) x = {x} and y = {y} => {x+y}")


def Assignment_Operator(x,y):
    x-=y
    print(f"Using Assignment Operator : (x-=y) => {x}")
    return (f"Using Assignment Operator : (x-=y) => {x}")


def comparison_Operator(x,y):
    print(f"Using comparison operator : (x > y) x = {x} and y = {y} => {x>y}")
    return (f"Using comparison operator : (x > y) x = {x} and y = {y} => {x>y}")


def logical_Operator(x,y):
    print(f"using logical Operator : (x and y) x = {x} and y = {y} => {x and y}")
    return (f"using logical Operator : (x and y) x = {x} and y = {y} => {x and y}")


def Identity_Operator(x,y):
    print(f"Using Identity Operator : (is) x = {x} and y = {y} => {x is y} ")
    return (f"Using Identity Operator : (is) x = {x} and y = {y} => {x is y} ")


def Membership_Operator():
    print(f"using membership operator : (str2 in str1) str1 = {str1} and str2 = {str2} => {str2 in str1}")
    return (f"using membership operator : (str2 in str1) str1 = {str1} and str2 = {str2} => {str2 in str1}")


#Task 4 : Python strings & formatting 
print("THIS IS PYTHON STRING AND FORMATTING")

def concatenation(string1, string2):
    # string3 = string1 + string2
    # print("Performing string concatenation => string1 + string = ", string3)
    return (f"Performing string concatenation => string1 + string = {string1+string2} ")

def f_string(string1, string2):
    print(f"applying f-string => string1 = {string1} and string2 = {string2}")
    return (f"applying f-string => string1 = {string1} and string2 = {string2}")

def escape_character(string1, string2):
    print(f"\t {string1} \t {string2} ")
    return (f"\n {string1} \n {string2}")
    # print(f"\" {string1} \" \"{string2}\"")

def string_method(string1, string2):
     a1 = string1.upper()
     print(f"Applying upper method : string = {string1} to {a1}  ")
     b1 = string1.lower()
     print(f"Applying lower method : string = {string1} to {b1}  ")
     c1 = string1.title()
     print(f"Applying title method : string = {string1} to {c1}")
     d1 = string1.replace(str1,str2)
     print(f"Applying replace method : string = {string1} to {d1}")
     return (f"Applying replace method : string = {string1} to {d1}")
def profile():
    result = ""
    for i in range(n):
        result += '---------------------------------------------\n'
        result += '         STUDENT PROFILE SYSTEM\n'
        result += '---------------------------------------------\n'
        result += f'Name:                           {name}\n'
        result += f'Roll no:                        {Roll_no}\n'
        result += f'Course:                         {program}\n'
        result += f'University:                     {university_name}\n'
        result += f'City:                           {city_name}\n'
        result += f'Age:                            {age}\n'
        result += f'Hobby:                          {hobby}\n'
        result += '---------------------------------------------\n'
        result += 'Welcome to Python Programming!\n\n'
    return result


# calling all the functions
output=""
output+= profile()
output+=Arithematic_Operator(num1,num2)
output+=Assignment_Operator(num1,num2)
output+=comparison_Operator(num1,num2)
output+=logical_Operator(num1,num2)
output+=Identity_Operator(num1,num2)
output+=Membership_Operator()
output+=concatenation(str1,str2)
output+=f_string(str1,str2)
output+=escape_character(str1,str2)
output+=string_method(str1,str2)

l = []
save = input("Do you want to save your profile (yes/no): ")
x= save.lower()
if x=="yes":
    with open("student_profile.txt","w") as f:
        f.write(output)
    print("Profile data saved to student_profile.txt")
