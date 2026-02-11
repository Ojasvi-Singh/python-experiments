#5.Check whether the quadratic equation has real roots or imaginary roots. Display the roots.

a=int(input("Enter the coefficient of x^2: "))
b=int(input("Enter the coefficient of x: "))
c=int(input("Enter the constant: "))

d=(b**2)- 4*(a*c)
if d>0:
    print("The roots are real")
    r1=(-b+(d**0.5))//2*a
    r2=(-b-(d**0.5))//2*a
    print("The roots are" ,r1,"and" ,r2)
elif d==0:
    print("The roots are real and equal")
    r=(-b+(d**0.5))//2*a
    print("The roots are" ,r,"and" ,r)
else:
    print("The roots are imaginary")
    
