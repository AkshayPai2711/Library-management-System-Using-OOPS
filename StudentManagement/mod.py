import json

next_id = 100


def load_data():
    try:
        with open("students.json", "r") as f:
            data = json.load(f)

            # fix next_id based on existing data
            global next_id
            if data:
                next_id = max(int(k) for k in data.keys()) + 1

            return data
    except:
        return {}


def save_data(student):
    with open("students.json", "w") as f:
        json.dump(student, f)


def add(student, name, age, number):
    global next_id

    student[str(next_id)] = {
        "name": name,
        "age": age,
        "number": number
    }

    print(f"Student '{name}' is allotted ID: {next_id}")
    next_id += 1

    save_data(student)


def viewall(student):
    if not student:
        print("No Students Enlisted")
        return

    print("\nID | Name | Age | Phone")
    print("-" * 35)

    for sid, data in student.items():
        print(f"{sid} | {data['name']} | {data['age']} | {data['number']}")


def search(student, sid):
    sid = str(sid)

    if sid in student:
        data = student[sid]
        print("\nStudent Found:")
        print(f"ID: {sid}")
        print(f"Name: {data['name']}")
        print(f"Age: {data['age']}")
        print(f"Phone: {data['number']}")
    else:
        print("Student not found.")


def delete(student, sid):
    sid = str(sid)

    if sid in student:
        del student[sid]
        print("Student deleted successfully.")
        save_data(student)
    else:
        print("Student not found.")


def update(student, sid):
    sid = str(sid)

    if sid in student:
        print("Enter new details:")

        name = input("New Name: ")
        age = input("New Age: ")
        number = input("New Phone: ")

        student[sid] = {
            "name": name,
            "age": age,
            "number": number
        }

        print("Student updated successfully.")
        save_data(student)
    else:
        print("Student not found.")