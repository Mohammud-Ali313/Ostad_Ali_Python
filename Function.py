
def my_function():
    print("My name is ali")

my_function()

def name(first_name,last_name):#parameter
    print(first_name + " " + last_name)

#name("md","ali")# if i use user input
fname = input("Enter your first name: ")
lname = input("Enter your last name: ")
name(fname,lname) 

#--------default function-------->>
def my_country(country="Bangladesh"):#default parameter
    print(f"I am from {country}")

# my_country()
my_country("india")

#-------------return function-------->>
def calculator(x):
    return x*2
print(f"result={calculator(5)}")

#------>create a normal calculator------------>> 
def basic_calculator(a,b,sign):
    if sign == '+':
        return a + b
    if sign == '-':
        return a - b
    if sign == '*':
        return a * b
    if sign == '/':
        return a/b
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
sign_input = input("enter sign(+,-,*,/): ")

print(basic_calculator(num1,num2,sign_input))
