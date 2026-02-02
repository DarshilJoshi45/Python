# write a program to calculate GST tax amount from given bill amount and tax rate 
bill_amount = float(input("Enter the bill amount :"))
GST_rate = float(input("Enter the GST rate(%) :"))

GST_amount = (bill_amount * GST_rate)/100
Total_ammount =bill_amount + GST_amount
print("GST Amount :",GST_amount)
print("Total Amount After GST:",Total_ammount)