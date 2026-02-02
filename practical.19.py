'''2) write a program to accept month number from user and display how many days month has. (use logical operator or)
    input : 1 output : this month has 31 days 
    input : 4 output : this month has 30 days '''

month = int(input("Enter month : "))

if month < 1 or month > 12:
    print("Invalid month number ")

elif month == 2:
    print("This month has 28 or 29 days")

elif (month <= 7 and month % 2 == 1) or (month > 7 and month % 2 == 0):
    print("This month has 31 days")

else:
    print("This month has 30 days")
