# 4) write a program to findout whether given year is millennium year or not. using if else 
# decision making statements.

year = int(input("Enter the year: "))

if year % 1000 == 0:
    print("It is a Millennium Year")
else:
    print("It is not a Millennium Year")
