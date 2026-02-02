# write a program to count words in given string 

text = input("Enter the string: ")

count = 0
words = text.split()

for word in words:
    count += 1

print("No. of Words:", count)
