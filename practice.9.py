# 1) write a program to convert 24 hours time into 12 hours format time and display it with AM PM message. 
# input : 15 hours 
# output  3 PM 

# input : 11 hours 
# output  11 AM 

# input : 25 hours 
# output  invalid input 

hours = int(input("Enter hours: "))

if hours == 0:
    print("12 AM")

if hours > 0 and hours < 12:
    print(hours, "AM")

if hours == 12:
    print("12 PM")

if hours > 12 and hours < 24:
    print(hours - 12, "PM")

if hours == 24:
    print("12 AM")

if hours > 24 :
    print("Invalid Input")

