num = int(input("Enter a number: "))
temp = num
order = len(str(num))
sum_of_powers = 0
while temp > 0:
   digit = temp % 10
   sum_of_powers += digit ** order
   temp //= 10
if num == sum_of_powers:
   print("It is an Armstrong number")
else:
   print("It is not an Armstrong number.")
