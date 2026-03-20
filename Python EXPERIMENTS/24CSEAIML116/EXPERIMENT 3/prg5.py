s1 = int(input("Subject 1: "))
s2 = int(input("Subject 2: "))
s3 = int(input("Subject 3: "))
s4 = int(input("Subject 4: "))
s5 = int(input("Subject 5: "))

total = s1 + s2 + s3 + s4 + s5
percentage = (total / 250) * 100

if percentage >= 90 and percentage<=100:
    grade = "O"
elif percentage >= 80 and percentage<90:
    grade = "E"
elif percentage >= 70 and percentage<80:
    grade = "A"
elif percentage >= 60 and percentage<70:
    grade = "B"
elif percentage >= 50 and percentage<60:
    grade = "C"
else:
    grade = "F"

print("Percentage:", percentage)
print("Grade:", grade)