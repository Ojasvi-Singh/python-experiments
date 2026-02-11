
total_seconds = int(input("Enter total seconds: "))
hours = total_seconds // 3600

remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60

seconds = remaining_seconds % 60

print(f"{total_seconds} seconds is equal to:")
print(f"{hours} Hours, {minutes} Minutes, and {seconds} Seconds")
