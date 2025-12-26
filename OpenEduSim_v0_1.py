class Student:
    def __init__(self, name, grade, percent):
        self.name = name
        self.grade = grade
        self.percent = percent

    def student_details(self):
        print(f"{self.name} is in class {self.grade}, with {self.percent}%")


# List to store all student objects
students = []

while True:
    choice = input("Do you want to enter data of a student? (Yes/No): \t")

    if choice.upper() == "YES":
        name = input("Enter student's name:\t ")
        grade = int(input("Enter student's grade:\t "))
        percent = int(input("Enter student's percentage: \t"))

        student = Student(name, grade, percent)
        students.append(student)

        view = input(f"Do you want to view {name}'s record? (Yes/No):\t ")
        if view.upper() == "YES":
            student.student_details()

    else:
        print("Thank you")

    exit_choice = input("Do you want to exit Profile Building Stage? (Yes/No):\t ")
    if exit_choice.lower() == "yes":
        break


print("\nAll Student Records:")
for s in students:
    s.student_details()