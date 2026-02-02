'''1) Write a program that takes a 5 subject marks from user. calculate total and average  and prints the grade using the following conditions:

| Percentage | Grade |
| ---------- | ----- |
| 90–100     | A+    |
| 80–89      | A     |
| 70–79      | B     |
| 60–69      | C     |
| 50–59      | D     |
| below 50   | Need to improve  |'''

marks_subject1 = int(input("Maths :"))
marks_subject2 = int(input("English :"))
marks_subject3 = int(input("Hindi :"))
marks_subject4 = int(input("Science :"))
marks_subject5 = int(input("Social :"))

total = marks_subject1 + marks_subject2 + marks_subject3 + marks_subject4 + marks_subject5
percentage = total / 5
 
print("Total Marks:", total)
print("Percentage:", percentage)

if percentage >= 90 and percentage <= 100 :
    print("Grade A+")
elif percentage >=80 and percentage <=89 :
    print("Grade A")
elif percentage >=70 and percentage <=79 :
    print("Grade B")
elif percentage >=60 and percentage <=69 :
    print("Grade C")
elif percentage >=50 and percentage <=59 :
    print("Grade D")
else :
    print("Need To Improve")

