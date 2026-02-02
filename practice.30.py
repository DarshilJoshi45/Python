# write a program to sum of all the values in tuple and also calculate average 

tuple = (10, 20, 30, 40, 50)
total = 0
count = 0

for item in tuple:
    total = total + item
    count = count + 1
average = total / count
print("Sum of tuple values =", total)
print("Average =", average)
