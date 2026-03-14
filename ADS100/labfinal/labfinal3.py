def print_pyramid(n):
    
     for i in range(1, n + 1):
        print(str(i) * i)
    
    
     for i in range(n, 0, -1):
        print(str(i) * i)

print_pyramid(5)