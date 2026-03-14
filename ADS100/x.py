"""name=['Ad','abi']
age=[23,34]

for name , age in zip(name,age):
    print(f"{name} is {age} years old")"""
# s=[x**2 for x in  range(2,10) ]
# print(s)
# m=[[i*j for j in range (5)] for i in range (3)]
# print(m) #matrix
# def square(num):
#     return num**2

# x=int(input("enter a number : "))
# print(square(x))
# def power(x,y):
#     return x**y
# a=int(input("enter a number : "))
# b=int(input("enter a number : "))
# print(power(a,b))
# numbers=[1,2,3,4,5]
# sqr_number=list(map(lambda x:x**2,numbers))
# print(sqr_number)
# a=[1,2,3,4,5]
# s=[]
# for i in a:
#     n=i**2
#     s.append(n)
# print(s)
# a=[1,2,3,4,5]
# for i in a:
#     n=i**2
#     print(n,end=" ")
# words=["apple","ice","cherry","kiwi","pear"]    
# long_words=list(filter(lambda word:len(word)>3,words))
# print(long_words)
# pairs=[(1,4),(3,2),(5,1)]
# pairs.sort(key=lambda x: x[1])
# print(pairs)
# 


# colour={ "red", "green","yellow","blue"}
# colour.add("black")
# print ("black" in colour)
# colour.remove("red")
# print (colour)
# print(sorted(colour))


# set1={1,2,3}
# set2={3,4,5}

# print(set1 | set2)
# print(set1 & set2)
# print(set1 - set2)



# def word_frequency(text):
#     word_count={}
#     words=text.split()
#     for word in words:
#         word= word.lower()
#         if word in word_count:
#             word_count[word]+=1
#         else:
#             word_count[word]=1

#     return word_count
# text=("FUCK YOU. How can you fucked up a simple input command?"
#             'What is the point of you being born?'
#             ' What did your mother push you out for? '
#             "You know what I think?"
#             "I think she should shove you back up the way you came"
#             "and see if she can get a return coupon to try again! "
#             "Because everything you do is so Felling! Disappointing!")
# print(word_frequency(text))











# def unique_ids(data):
#     return set(data)
# dataset = [101 ,102,104,101,102]
# print(unique_ids(dataset))

# dataset = [101 ,102,104,101,102]
# print(set(dataset))         



class Phonebook :
    def __init__(self):
        self.Phonebook= {}
    def add_contact ( self , name , phone_number ):
        self.Phonebook[name]=phone_number
    def search_contact(self,name):
        return self.Phonebook.get(name, "Contact not found")
    def delete_contact(self,name):
        if name in self.Phonebook:
            del self.Phonebook[name]
            return f"{name} deleted from Phonebook"
        return "Contact not found"
phonebook=Phonebook()
phonebook . add_contact ( "Alice" , " 1234567890 ")
phonebook . add_contact ( "Bob" , " 9876543210 ")
print ( phonebook . search_contact ("Alice" ))
phonebook.delete_contact("Alice")
print ( phonebook . search_contact ("Alice" ))