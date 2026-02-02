#write a program to convert 4 digit amount into words
#input :1234 output one two three four 


words = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']

number = input("Enter a 4-digit number: ")

d1 = words[int(number[0])]
d2 = words[int(number[1])]
d3 = words[int(number[2])]
d4 = words[int(number[3])]

print(d1, d2, d3, d4)
