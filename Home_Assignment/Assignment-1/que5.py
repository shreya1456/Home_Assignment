"""Write a program to input the marks of 6 subjects. Calculate total, average, percentage,
and grade according to the rules below:
o Distinction: 85% or above
o First Division: 70% and above
o Second Division: 55% and above
o Third Division: 45% and above
o Fail: Below 45%"""

marks = []
for i in range(6):
    m = float(input(f"Enter marks for subject {i+1}: "))
    marks.append(m)

total = sum(marks)
average = total / 6
percentage = (total / 600) * 100

print("\nTotal:", total)
print("Average:", average)
print("Percentage:", percentage)

if percentage >= 85:
    grade = "Distinction"
elif percentage >= 70:
    grade = "First Division"
elif percentage >= 55:
    grade = "Second Division"
elif percentage >= 45:
    grade = "Third Division"
else:
    grade = "Fail"

print("Grade:", grade)