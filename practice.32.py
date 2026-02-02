# write a program to count digits in given string 

text = input("Enter the string: ")

count = 0

for ch in text:
    if ch.isdigit():
        count += 1

print("Number of digits:", count)
