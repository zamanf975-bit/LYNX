"""a=int(input("enter a number: "))
b=int(input("enter a number: "))
if b>a:
    print("b is greater than a")
elif a==b:
    print("a & b is equal")

else:
     print("a is greater than b")"""
"""a=int(input("enter a number: "))
if a>10:
    print("a is above 10")
    if a>20:
        print("a is also above 20!")
    else:
        print("but not above 20")
else:
    print("a is lower than 10")"""
"""for i in range (1,6,2):
    print(i)
for x in range (3):
    print(x)
else:
    print("loop finished")"""
'''fruits=['apple','banana','cherry']
#for fruit in fruits:
   # print(fruits,end=",")
colors=['red','blue','green']
for color in colors:
    for fruit in fruits:
        print(color,fruit)'''
'''i=5
while i>0:
    print(i)
    i=i-1'''
n=int(input("enter a number: "))
if n<2:
 print("not prime")
else:
 for i in range (2,n):
    if n%2==0:
        print("not prime ")
        break
    
 else:
  print("prime")