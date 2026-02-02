#7) write a program to decide which is cheaper approach to go from ahmedabad to delhi. by car or by train. consider person has his own petrol car  and he prefer to travel by 1st class train 

car_expences = int(input("Enter the cost of Patrol for car :"))
train_expences = int(input("Enter the cost of Train Ticket :"))

if car_expences > train_expences:
    print("Train is the Cheaper Approach to go from Ahamdabad to Delhi.")
else:
    print("Car is the cheper Aproach to go from Ahamdabad to Delhi.")
