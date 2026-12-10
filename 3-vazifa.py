students = ["Ali", "Vali", "Sardor", "Jasur"]

student = input("Yangi o'quvchi ismini kiriting: ").title()

if student not in students:
    students.append(student)
    print(students)
else:
    print("Bu o'quvchi ro'yxatda bor")
