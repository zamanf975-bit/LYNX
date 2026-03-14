# x = "awesome"

# def myfunc():
#  x = "fantastic"
#  print("Python is " + x)

# myfunc()

# print("Python is " + x)
# s="acf"
# s.upper()
# print(s.upper())


# MAX_USER=100
# MAX_USER=200
# print(MAX_USER)

# age=21
# if age>=18:
#     print("verify")
# else :
#     print("not verified")
# x=int(input("enter a number : "))
# if x%2==0:
#     print("even")
# else :
#     print("odd")
# y=int(input("enter a number : "))
# z=int(input("enter a number : "))
# if x>y and x>z:
#     print("x is greater then y&z")
# elif y>x and y>z:
#     print("y is greater then x&z ")
# else:
#     print("z is greater then x&z")

# name = input("enter your name : ")
# age= int(input ("enter your age : "))
# print(f"Hello {name} !! Your {age} years old")

# x=int(input("enter a num :"))
# # # y=int(input("enter a num :"))
# # # average=(x+y)/2
# # # print(average)
# # # square=x**2
# # # print(square)
# # n=input("enter a num : ")
# # print(f"{n}+{n*2}+{n*3}")
# name= input("enter your name: ")
# # .split()
# # print(name)
# y=name*x
# print(y)
# question = input("C to F or F to C ?? : ")
# x="F to C"
# y="C to F"
# if question== y :
#     c=float(input("enter Celsius value: "))
#     c_TO_f=(c*9/5)+32
#     print(c_TO_f)
# elif question==x:
#     f=float(input("enter Fahrenheit value: "))
#     f_To_c=(f-32)*5/9
#     print(f_To_c)
# weight_kg=45
# weight_pounds=weight_kg*2.20462
# print(weight_pounds)    
# weight=float(input("enter weight in pounds:"))
# weight_in_pounds=weight/2.20462
# print(weight_in_pounds)
# weight=float(input("enter your weight in kg:"))
# hight=float(input("enter your hight in meters:"))
# bmi=weight/(hight**2)
# if bmi<18.5:
#     print("you are under weight")
# elif bmi>18.5 and bmi<25:
#     print("you are normal weight")
# elif bmi>25 and bmi<29.999:
#     print("you are overweight")
# elif bmi>30:
#     print("you are obese")
def word_f(text):
    word_count={} 
    words=text.split()
    for word in words:
        word=word.lower()
        if word in word_count:
            word_count[word]+=1
        else:
            word_count[word]=1
    return word_count
n=input("enter what's in your mind :")
print(word_f(n))