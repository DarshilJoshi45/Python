# write a program to make sum of all digits 
# input : 12345 process =  1+2+3+4+5 = output : fifteen 

number = int(input("Enter number: "))
result = 0
words = ["zero","one","two","three","four","five","six","seven","eight","nine",
    "ten","eleven","twelve","thirteen","fourteen","fifteen",
    "sixteen","seventeen","eighteen","nineteen","Twenty"]

while number > 0:
    letter = number % 10
    result = result + letter
    number = number // 10

print("result:", words[result])
