'''3) write a program to accept 2 number from user. and accept choice for operations.
operations will be addition, subtraction, multiplication, division
do operation and display result as per user choice using switch statements.'''

num1 = int(input("Enter the Number1 :"))
num2 = int(input("Enter the Number2 :"))

print("Choise 1 : Addition")
print("Choise 2 : Subtraction")
print("Choise 3 : Multiplication")
print("Choise 4 : Division")

choise = int(input("Enter your choise :"))

if choise == 1:
    print("Addition",num1+num2)
if choise == 2:
    print("Subtraction",num1-num2)
if choise == 3:
    print("Multiplication",num1*num2)
if choise == 4:
    print("Division",num1/num2)
else :
    ("Invalid Choise")
