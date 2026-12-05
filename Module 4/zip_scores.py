students = ["olena", "taras", "iryna", "dmytro"]
scores = [420, 380, 510, 400]
passed_students = []

for student, score in zip(students, scores):
    print(f"{student}: {score} XP")
    if score >= 400:
        passed_students.append(student)

print(f"Passed: {passed_students}")