#write a program to convert given minutes into hours and remaining minutes
#input : 150 minutes 
#output : 2 hours and 30 minutes 

minutes = int(input("Enter the minutes : "))
hours = minutes //60
print("inputs :" ,minutes,"minutes")
extra_minutes = minutes % 60
print("outputs :",hours,"hours" and extra_minutes,"minutes")
