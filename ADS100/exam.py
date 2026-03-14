try:
    numerator=int(input("enter a numerator : "))
    denominator=int(input("enter a denominator: "))
    result=numerator/denominator
    print(result)

except Exception as e:
   print(f"an un expected error occurred {e} ")
   print(f"the type of error was {type(e)}")