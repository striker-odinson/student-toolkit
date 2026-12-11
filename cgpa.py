print("CGPA CALCULATOR")

subjects = int(input("Enter number of subjects: "))

total = 0

for i in range(subjects):
    grade = float(input(f"Enter grade points for subject {i+1}: "))
    total += grade

cgpa = total / subjects

print("Your CGPA is:", round(cgpa, 2))