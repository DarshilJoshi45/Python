#write a program to findout whether given year is millenium year or not 

year = int(input("Enter the year : "))

if year % 1000 == 0 : 
    print("This Year Is Millinium Year")
else:
    print("This Year Is Not Millinium Year")