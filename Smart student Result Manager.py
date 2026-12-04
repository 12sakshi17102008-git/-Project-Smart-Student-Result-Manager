# Smart Student Result Manager

student_name = input("Enter Student Name: ")

python_marks = float(input("Enter Python Marks: "))
ai_marks = float(input("Enter AI Marks: "))
maths_marks = float(input("Enter Maths Marks: "))

# Calculate total and percentage
total = python_marks + ai_marks + maths_marks
percentage = total / 3

# Assign grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
else:
    grade = "D"

# Display result
print("\n===== STUDENT RESULT =====")
print("Student Name:", student_name)
print("Total Marks:", total)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)