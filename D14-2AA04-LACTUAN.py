# Student Grade Management System

students = ["Alice", "Bob", "Charlie", "David", "Emma"]
grades = [90, 85, 92, 78, 88]

def display_students():
    print("\n--- STUDENT RECORDS ---")
    for i in range(len(students)):
        print(f"{i}. {students[i]} - Grade: {grades[i]}")

def search_student(name):
    for i in range(len(students)):
        if students[i].lower() == name.lower():
            print(f"{students[i]} found! Grade: {grades[i]}")
            return i

    print("Student not found.")
    return -1

def calculate_average():
    average = sum(grades) / len(grades)
    print(f"Average Grade: {average:.2f}")

# Function to find highest and lowest grades
def find_highest_lowest():
    print("Highest Grade:", max(grades))
    print("Lowest Grade:", min(grades))

def update_grade(index, new_grade):
    if 0 <= index < len(grades):
        grades[index] = new_grade
        print("Grade successfully updated!")
    else:
        print("Invalid student index.")

while True:
    print("\n=== STUDENT GRADE MANAGEMENT ===")
    print("1. Display Students")
    print("2. Search Student")
    print("3. Calculate Average")
    print("4. Find Highest and Lowest Grade")
    print("5. Update Student Grade")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_students()

    elif choice == "2":
        name = input("Enter student name: ")
        search_student(name)

    elif choice == "3":
        calculate_average()

    elif choice == "4":
        find_highest_lowest()

    elif choice == "5":
        display_students()
        index = int(input("Enter student index to update: "))
        new_grade = float(input("Enter new grade: "))
        update_grade(index, new_grade)

    elif choice == "6":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice. Try again.")