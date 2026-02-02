#write a program to convert 3 digit amount into words
#input :123 output one two three

numbers = input("Enter 3 Digit amount")
numbers = int(numbers)

#asummed number is 183
last = numbers % 10
print(last)

#get middle number
middle = numbers //10
print(middle)

first = numbers // 100
print (first)



