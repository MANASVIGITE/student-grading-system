print('=' * 40)
print("STUDENT GRADING SYSTEM".center(40))
print('=' * 40)

n = int(input("Enter the number of subjects: "))

marks = []

for i in range(n):
    mark = float(input(f"Subject {i+1}: "))

    if mark < 0 or mark >100:
        print("Invalid Marks")
    else:
        marks.append(mark)

total = sum(marks)
percentage = total / n

if(percentage >= 91):
    grade = "A+"
    remark = "Outstanding"
elif(percentage >= 81):
    grade = "A"
    remark = "Excellent"
elif(percentage >= 71):
    grade = "B+"
    remark = "Very Good"
elif(percentage >= 61):
    grade = "B"
    remark = "Good"
elif(percentage >= 51):
    grade = "C+"
    remark = "Average"
elif(percentage >= 41):
    grade = "C"
    remark = "Satisfactory"
elif(percentage >= 31):
    grade = "D+"
    remark = "Needs Improvement"
elif(percentage >= 21):
    grade = "D"
    remark = "Poor"
elif(percentage >= 11):
    grade = "E"
    remark = "Disappointing"
else:
    grade = "F"
    remark = "Seriously Disappointing"
if(percentage >= 35.00):
    result = "Pass"
else:
    result = "Fail"


print("\nRESULT")
print("-" * 30)
print(f"Total: {total}")
print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {grade}")    
print(f"Result: {result}")
print(f"Remark: {remark}")

