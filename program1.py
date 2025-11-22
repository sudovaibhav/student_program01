import sys

if len(sys.argv) != 6:
    print("Usage: python student.py <mark1> <mark2> <mark3> <mark4> <mark5>")
    sys.exit(1)

marks = [float(sys.argv[i]) for i in range(1, 6)]
average = sum(marks) / len(marks)

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "Fail"

print("\n--- Result ---")
print("Average Marks:", average)
print("Grade: ", grade)