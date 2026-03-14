#"""" def add_numbers(a,b):
#     result=a+b
#     return result

# add_numbers(3,5)

# n=int(input("Enter a number : "))
# factorial = 1
# for i in range(1,n+1):
#       factorial *=i
# print(factorial)
# def my_function():
#     print("hi")
# my_function()
# def my_function(name):
#     print("name"+ name)
# my_function("zaman")
# my_function("fahad")
# def my_function(fname,lname):
#     print(fname+""+lname)
# my_function("Fahad","zaman")
# def my_function(name3,name2,name1):
#     print("name"+ name3)
# my_function(name3="mike",name2="monika",name1="john")
# def my_function(**name):
#     print("His last name is " + name ["lname"])
# my_function(fname="mike",lname="monika")""""
# def my_function(food):
#     for i in food:
#         print(i)
# fruits=["orange","apple","cherry"]
# my_function(fruits)
# n=int(input("Enter a number : "))
# factorial = 1
# for i in range(1,n+1):
#       factorial *=i
# print(factorial)
# Program to generate the Fibonacci sequence up to a certain number


# n = int(input("Enter the limit: "))
# a, b = 0, 1
# print("Fibonacci sequence up to", n, ":")
# while a <= n:
#     print(a, end=" ")
#     c = a + b
#     a = b
#     b = c
# total_sum=0
# for num in range(10,101):
#     if num% 2 !=0:
#         total_sum+=num
# print(f"The sum of all odd numbers between 10 and 100 is: {total_sum}")
# Step 1: Take a string input from the user
# user_string = input("Enter a string: ")
# reversed_string = user_string[::-1]

# if user_string == reversed_string:
#     print("The string is a palindrome.")
# else:
#     print("The string is not a palindrome.")
# Step 1: Take multiple numbers as input and store them in a list

# n=int(input("enter a number : "))
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print("sum=", sum)
    
# n = int(input("Enter a number: "))
# sum = 0
# i = 1
# while i <= n:
#     sum += i
#     i += 1
# print("sum=", sum)
    
# def calculate_area(length,width):
#     return length*width
# def calculate_perimeter(length,width):
#     return 2*(length+width)
# print(calculate_area(5, 3))
# print(calculate_perimeter(5, 3))
# def categorize_number(number):
#     if number > 0:
#         return "positive"
#     elif number < 0:
#         return "negative"
#     else:
#         return "zero"
# print(categorize_number(5))
# def fibonacci(n):
#     a,b=0,1
#     count=1
#     while count<n:
#         print(a, end=" ")
#         a,b=b,a+b
#         count+=1
# n_terms= int(input("enter the number of term: "))
# fibonacci(n_terms)








# def finding_largest_number(a,b):
#     if a>b:
#         return "a is the largest number "
#     elif a<b:
#         return "b is the largest number "
#     else:
#         return "both are equal"
# x=int(input("Enter a number : "))
# y=int(input("Enter a number : "))
# print(finding_largest_number(x,y))


# def checkEvenOdd(x):
#     if x%2==0:
#         return "the number is even "
#     else : 
#         return "the number is odd "
# x=int(input("Enter a number : "))
# print(checkEvenOdd(x))

# def Palindrome(word):
#     x=word[::-1]
#     if word==x:
#         return  "the string is a Palindrome"
#     else:
#         return  "the string is not a Palindrome"
# chudingpong=input("Enter a string: ")
# print (Palindrome(chudingpong))

# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact
# x=int(input("Enter a number : "))
# print(factorial(x))

# def  Fibonacci_sequence(n):
#     a,b=0,1
#     count=1
#     while  count<n:
#         print(a,end=" ")
#         a,b=b,a+1
#         count+=1
# n_terms= int(input("Enter a number : "))
# print(Fibonacci_sequence(n_terms))      

# def find_GCD(a,b):

#     while b!=0:
#         a,b=b,a%b
#     return a
# x=int(input("Enter a number : "))
# y=int(input("Enter a number : "))
# print("the greatest common divisor of", x,"and", y, "is:" , find_GCD(x,y) )

# def find_sum(*numbers):
#     sum=0
#     for num in numbers:
#         sum+=num
#     return sum
# result= find_sum(29,69,21,4342,43,32,343432422)
# print("The sum of these numbers are ", result)

x=float(input ("enter a num : "))
o=input("enter a operator : ")
y=float(input ("enter a num : "))
def addition(x,y):
    return x+y
def subtraction(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def division (x,y):
    if y != 0:
        return x / y
    else:
        return "Error! Division by zero."

if o=="+":
    result=addition(x,y)
elif o=="-":
   result=subtraction(x,y)

elif  o=="*":
    result=multiplication(x,y)
elif  o=="/":
    result=division (x,y)
else:
    result=["FUCK YOU. How can you fucked up a simple input command?"
            'What is the point of you being born?'
            ' What did your mother push you out for? '
            "You know what I think?"
            "I think she should shove you back up the way you came"
            "and see if she can get a return coupon to try again! "
            "Because everything you do is so Felling! Disappointing!"]

print(result)

