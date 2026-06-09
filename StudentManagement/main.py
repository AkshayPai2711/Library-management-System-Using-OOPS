import mod

student = mod.load_data()

while True:
    print("\n" + "="*30)
    print(" Student Management System ")
    print("="*30)

    print("""1. Add Student
2. View All Students
3. Search Student
4. Delete Student
5. Update Student
6. Exit""")

    try:
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            name = input("Enter Student Name: ")
            age = int(input("Enter Student Age: "))
            number = input("Enter Phone Number: ")

            mod.add(student, name, age, number)

        elif choice == 2:
            mod.viewall(student)

        elif choice == 3:
            sid = int(input("Enter Student ID to search: "))
            mod.search(student, sid)

        elif choice == 4:
            sid = int(input("Enter Student ID to delete: "))
            mod.delete(student, sid)

        elif choice == 5:
            sid = int(input("Enter Student ID to update: "))
            mod.update(student, sid)

        elif choice == 6:
            print("Thank You!")
            break

        else:
            print("Enter a valid operation")

    except ValueError:
        print("Invalid input! Please enter correct data.")