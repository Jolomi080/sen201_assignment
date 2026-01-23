students = []

def get_matric_number():
    try:
        return int(input("Enter student matric number: "))
    except ValueError:
        print("Invalid input, matric number must be an integer.")
        return None

def add_student():
    name = input("Enter student name: ")
    matric_number = get_matric_number()
    if matric_number is None:
        return

    students.append({"name": name, "matric_number": matric_number})
    print("Student data added successfully")

def view_students():
    if not students:
        print("Student data not available.")
    else:
        for student in students:
            print(f"Name: {student['name']}, Matric Number: {student['matric_number']}")

def search_student():
    matric_number = get_matric_number()
    if matric_number is None:
        return

    for student in students:
        if student["matric_number"] == matric_number:
            print(f"Student data found: {student['name']}")
            return
        else:
            print("Student data not found.")

def delete_student():
    matric_number = get_matric_number()
    if matric_number is None:
        return
    for i in range(len(students)):
        if students[i]["matric_number"] == matric_number:
            del students[i]
            print("Student data deleted successfully")
            return
        else:
            print("Student data not found.")


def main():
    while True:
        print("\nStudent Management System")
        print("1. Add student")
        print("2. View students")
        print("3. Search student")
        print("4. Delete student data")
        print("5. Exit")

        choice = (int(input("Pick an option: ")))

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            delete_student()
        elif choice == 5:
            print("Thank you for using this program.")
            break
        else:
            print("Invalid option, try again.")


main()
