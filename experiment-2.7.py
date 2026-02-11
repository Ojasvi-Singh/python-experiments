
day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    is_leap = True
else:
    is_leap = False

days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if is_leap:
    days_in_month[2] = 29


day = day + 1  


if day > days_in_month[month]:
    day = 1       
    month += 1    

    if month > 12:
        month = 1   
        year += 1  

print(f"day={day} month={month} year={year}")
