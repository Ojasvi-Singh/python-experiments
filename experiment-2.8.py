s1=int(input("Enter marks in subject 1: "))
s2=int(input("Enter marks in subject 2: "))
s3=int(input("Enter marks in subject 3: "))
s4=int(input("Enter marks in subject 4: "))
s5=int(input("Enter marks in subject 5: "))

perc=(s1+s2+s3+s4+s5)/5.0 
CGPA=perc/10.0

print(f"Percentage:{perc:.2f}%")
print(f"CGPA:{CGPA:.2f}")


if CGPA < 0 or CGPA > 10:
    print("Invalid")
elif CGPA <= 3.4:
    print("Your grade is F")
elif CGPA <= 5.0:
    print("Your grade is C+")
elif CGPA <= 6.0:
    print("Your grade is B")
elif CGPA <= 7.0:
    print("Your grade is B+")
elif CGPA <= 8.0:
    print("Your grade is A")
elif CGPA <= 9.0:
    print("Your grade is A+")
else:
    print("Your grade is O")
