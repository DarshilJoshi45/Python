# 2) write a program to accept length and width of two different farm from user. 
# and findout & display which farm is bigger 

l1 = float(input("Enter length of first farm: "))
w1 = float(input("Enter width of first farm: "))


l2 = float(input("Enter length of second farm: "))
w2 = float(input("Enter width of second farm: "))

area1 = l1 * w1
area2 = l2 * w2


if area1 > area2:
    print("First farm is bigger")
elif area2 > area1:
    print("Second farm is bigger")
else:
    print("Both farms are of equal size")
