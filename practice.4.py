#write a program to convert 3 digit amount into words
#input :123 output one hundred twenty three

numbers = int(input("Enter a 3 digit number: "))

ones = ['zero','one','two','three','four','five','six','seven','eight','nine']
tens = ['','ten','twenty','thirty','forty','fifty','sixty','seventy','eighty','ninety']

last = numbers % 10
middle = (numbers // 10) % 10
first = numbers // 100

print(ones[first], 'hundred',tens[middle],ones[last])
