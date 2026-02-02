# 1    -8   27  -64  .....    1000

number = 1
cube = 0

while number < 11:
    cube = number * number * number

    if number % 2 == 0:
        print(-cube, end=' ')
    else:
        print(cube, end=' ')

    number = number + 1

