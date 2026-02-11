#3.Find the greatest among the two numbers. If numbers are equal than print “numbers are equal”.

a=int(input("Enter number 1: "))
b=int(input("Enter number 2: "))
if a==b:
    print("Both numbers are equal")
elif a>b:
    print(a,"is greater than" ,b)
else:
    print(b,"is greater than" ,a)
