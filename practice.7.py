#write a program to convert given grams into kg and remaining grams
#input : 2500 grams
#output : 2 kg and 500 grams 

grams = int(input("Enter the Grams : "))

kg = grams // 1000
extra_grams = grams % 1000

print("Input :", grams, "grams")
print("Output :", kg, "kg", extra_grams, "grams")

