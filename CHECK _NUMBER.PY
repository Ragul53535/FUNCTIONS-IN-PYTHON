#write a code to find given number is odd or even using 4 types of function based on parameter and return type

#with parameter with return type:

def check(number):
    if number % 2 == 0:
        return "it is even number"
    else:
        return "it is odd number"

    
num = int(input("enter the number:"))
result = check(num)
print(result)

#no parameter no return type:

def check_number():
    num = int(input("enter the number:"))
    if num % 2 == 0:
        print("it is even number")
    else:
        print("it is odd number")

check_number()

#with parameter no return type:

def check(number):
    if number % 2 == 0:
        print("it is even number:")
    else:
        print("it is odd number:")
        

num = int(input("enter the number:"))
check(num)

#no parameter with return type:

def check_number():
    num = int(input("enter the number:"))
    if num % 2 == 0:
        return "it is even number"
    else:
        return "it is odd number"

    
result = check_number()
print(result)