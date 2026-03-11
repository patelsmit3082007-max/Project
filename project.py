students = []
deleted_stack = []

# Add student
def add_student():
    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))
    course = input("Enter Course: ")

    students.append([id, name, marks, course])
    print("Student added")

# Display students
def display():
    for s in students:
        print(s)

# Search student
def search():
    key = int(input("Enter ID to search: "))
    for s in students:
        if s[0] == key:
            print("Found:", s)
            return
    print("Student not found")

# Delete student
def delete():
    key = int(input("Enter ID to delete: "))
    for s in students:
        if s[0] == key:
            students.remove(s)
            deleted_stack.append(s)
            print("Student deleted")
            return
    print("Student not found")

# Undo delete
def undo():
    if deleted_stack:
        s = deleted_stack.pop()
        students.append(s)
        print("Delete undone")
    else:
        print("Nothing to undo")

# Sort by marks
def sort_marks():
    students.sort(key=lambda x: x[2])
    print("Sorted by marks")

while True:
        print("\n1 Add")
        print("2 Delete")
        print("3 Search")
        print("4 Display")
        print("5 Sort by Marks")
        print("6 Undo Delete")
        print("7 Exit")

        ch = int(input("Enter choice: "))

        if ch == 1:
            add_student()
        elif ch == 2:
            delete()
        elif ch == 3:
            search()
        elif ch == 4:
            display()
        elif ch == 5:
            sort_marks()
        elif ch == 6:
            undo()
        elif ch == 7:
            break