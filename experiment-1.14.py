numbers = (10, 20, 56, 78, 89)
num = int(input("Enter a number to search: "))

if num in numbers:
    print(f"Yes, {num} is in the sequence.")
else:
    print(f"No, {num} is NOT in the sequence.")
