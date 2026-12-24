FILE_NAME = "students.txt"

def add_student():
    roll = input("Enter Roll Number🔢: ")
    name = input("Enter Name👨‍🎓: ")
    student_class = input("Enter Class🎓: ")

    with open(FILE_NAME, "a") as file:
        file.write(roll + "," + name + "," + student_class + "\n")

    print("Student added successfully.\n")


def view_students():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.readlines()
            if not data:
                print("No student records found.\n")
                return

            print("Student Records:")
            for line in data:
                roll, name, student_class = line.strip().split(",")
                print("Roll:", roll, "| Name:", name, "| Class:", student_class)
            print()
    except:
        print("File not found.\n")


def search_student():
    search_roll = input("Enter Roll Number to search🔎: ")
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                roll, name, student_class = line.strip().split(",")
                if roll == search_roll:
                    print("Student Found:", roll, name, student_class)
                    found = True

        if not found:
            print("Student not found.\n")
    except:
        print("File not found.\n")


def update_student():
    search_roll = input("Enter Roll Number to update🔃🔄️: ")
    updated = False

    try:
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()

        with open(FILE_NAME, "w") as file:
            for line in lines:
                roll, name, student_class = line.strip().split(",")

                if roll == search_roll:
                    name = input("New Name: ")
                    student_class = input("New Class: ")
                    file.write(roll + "," + name + "," + student_class + "\n")
                    updated = True
                else:
                    file.write(line)

        if updated:
            print("Student updated successfully.\n")
        else:
            print("Student not found.\n")

    except:
        print("File not found.\n")


def delete_student():
    search_roll = input("Enter Roll Number to delete✂️: ")
    deleted = False

    try:
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()

        with open(FILE_NAME, "w") as file:
            for line in lines:
                roll, name, student_class = line.strip().split(",")

                if roll != search_roll:
                    file.write(line)
                else:
                    deleted = True

        if deleted:
            print("Student deleted successfully.\n")
        else:
            print("Student not found.\n")

    except:
        print("File not found.\n")


def menu():
    while True:
        print("=" *42) 
        print("     🔖STUDENT MANAGEMENT SYSTEM🎒")
        print("=" *42) 
        print("1. Add Student➕")
        print("2. View Students🫵")
        print("3. Search Student🔎")
        print("4. Update Student🔃🔄️")
        print("5. Delete Student✂️")
        print("6. Exit🚪")
        print("=" *42) 

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Program ended")
            print("                                                                  Thankewwwww                                 ")
            break
        else:
            print("Invalid choice\n")
            print()


menu()