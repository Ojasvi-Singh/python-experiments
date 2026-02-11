n = 5 

for i in range(n):
    if i == 0:       
        for j in range(1, n + 1):
            print(j, end="")
    
        for j in range(n - 1, 0, -1):
            print(j, end="")
    
    else:   
        for j in range(1, n - i + 1):
            print(j, end="")
        stars = "* " * i
        print(stars.rstrip(), end="") 
        
        for j in range(n - i, 0, -1):
            print(j, end="")
    
    print()
