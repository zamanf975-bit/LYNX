numbers = list(map(int, input("Enter numbers: ").split()))
print(numbers)
sum_even=0
for i in (numbers):
    if i%2==0:
        print("even",i)
        sum_even+=i
    else:
        print("odd",i)
print(sum_even)


def word_f(MAP):
    x="gold"
    word_count=0 
    words=MAP.split()
    for word in words:
        word=word.lower()
        if x in word_count:
            word_count[word]+=1
        else:
            word_count[word]=1
    return word_count
n=input("enter coded map :")
print(word_f(n))
  
n=[1,2,3,4,5,6]
n.sort
for i in n:
    if i==(max(n)):
        print("maximum",i)
print(f"second highest number in {n[4]}")


n=[1,2,3,4,5,6]
x=[]
y=[]
def check(n):
    for i in n:
        if i%2==0:
            x.append(i)
        else:
            y.append(i)
    print(x)
    print(y)
check(n)