# write a program to convert all negative values into positive values in the same list 

numbers = [10, -5, 3, -8, -2, 7]

for i in range(len(numbers)):
    if numbers[i] < 0:
        numbers[i] = -numbers[i]

print(numbers)

