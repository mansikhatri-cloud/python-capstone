"""
Student Marks Management System
Concepts used: Lists, Dictionaries, and Functions.
Run: python main.py
"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "students.json"
SUBJECTS = ["English", "Mathematics", "Python", "Computer Science", "Statistics"]
MAX_MARKS = 100

def load_students():
    """Load student records from JSON. Return an empty list if no file exists."""
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            records = json.load(file)
        return records if isinstance(records, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read student data. Starting with an empty record list.")
        return []

def save_students(students):
    """Save the complete list of student dictionaries to JSON."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)

def calculate_total(marks):
    return sum(marks.values())

def calculate_percentage(marks):
    possible = len(marks) * MAX_MARKS
    return (calculate_total(marks) / possible * 100) if possible else 0.0

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"

def find_student(students, roll_no):
    """Return a student dictionary by roll number, or None."""
    for student in students:
        if student["roll_no"].lower() == roll_no.strip().lower():
            return student
    return None

def add_student(students, name, roll_no, marks):
    name = name.strip()
    roll_no = roll_no.strip()
    if not name:
        raise ValueError("Student name cannot be empty.")
    if not roll_no:
        raise ValueError("Roll number cannot be empty.")
    if find_student(students, roll_no):
        raise ValueError("A student with this roll number already exists.")
    if set(marks) != set(SUBJECTS):
        raise ValueError("Marks must be provided for all five subjects.")
    for subject, mark in marks.items():
        if not isinstance(mark, (int, float)) or isinstance(mark, bool) or not 0 <= mark <= MAX_MARKS:
            raise ValueError(f"{subject} marks must be between 0 and {MAX_MARKS}.")
    student = {"name": name, "roll_no": roll_no, "marks": dict(marks)}
    students.append(student)
    return student

def update_marks(students, roll_no, subject, new_mark):
    student = find_student(students, roll_no)
    if student is None:
        raise ValueError("Student not found.")
    if subject not in SUBJECTS:
        raise ValueError("Invalid subject.")
    if not isinstance(new_mark, (int, float)) or isinstance(new_mark, bool) or not 0 <= new_mark <= MAX_MARKS:
        raise ValueError(f"Marks must be between 0 and {MAX_MARKS}.")
    student["marks"][subject] = new_mark
    return student

def delete_student(students, roll_no):
    student = find_student(students, roll_no)
    if student is None:
        return False
    students.remove(student)
    return True

def display_student(student):
    total = calculate_total(student["marks"])
    percentage = calculate_percentage(student["marks"])
    grade = calculate_grade(percentage)
    print("\n" + "-" * 58)
    print(f"Name       : {student['name']}")
    print(f"Roll No.   : {student['roll_no']}")
    for subject in SUBJECTS:
        print(f"{subject:<18}: {student['marks'][subject]:>6}")
    print(f"Total      : {total}/{len(SUBJECTS) * MAX_MARKS}")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Grade      : {grade}")
    print("-" * 58)

def display_all(students):
    if not students:
        print("\nNo student records found.")
        return
    print("\n{:<18} {:<14} {:>8} {:>12} {:>8}".format("Name", "Roll No.", "Total", "Percentage", "Grade"))
    print("-" * 65)
    for student in students:
        total = calculate_total(student["marks"])
        percentage = calculate_percentage(student["marks"])
        print("{:<18} {:<14} {:>8} {:>11.2f}% {:>8}".format(
            student["name"][:17], student["roll_no"][:13], total, percentage, calculate_grade(percentage)))

def class_statistics(students):
    if not students:
        return {"count": 0, "class_average": 0.0, "topper": None}
    percentages = [(calculate_percentage(s["marks"]), s) for s in students]
    average = sum(p for p, _ in percentages) / len(percentages)
    topper = max(percentages, key=lambda item: item[0])[1]
    return {"count": len(students), "class_average": average, "topper": topper}

def read_marks():
    marks = {}
    for subject in SUBJECTS:
        while True:
            raw = input(f"Enter {subject} marks (0-100): ").strip()
            try:
                mark = float(raw)
                if not 0 <= mark <= MAX_MARKS:
                    print("Marks must be between 0 and 100.")
                    continue
                marks[subject] = mark
                break
            except ValueError:
                print("Please enter a valid number.")
    return marks

def main():
    students = load_students()
    while True:
        print("\n===== STUDENT MARKS MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update subject marks")
        print("5. Delete student")
        print("6. Class statistics")
        print("7. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            try:
                add_student(students, name, roll_no, read_marks())
                save_students(students)
                print("Student record added successfully.")
            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            display_all(students)

        elif choice == "3":
            roll_no = input("Enter roll number to search: ")
            student = find_student(students, roll_no)
            if student:
                display_student(student)
            else:
                print("Student not found.")

        elif choice == "4":
            roll_no = input("Enter roll number: ")
            subject = input(f"Enter subject {SUBJECTS}: ").strip()
            try:
                mark = float(input("Enter new marks: "))
                update_marks(students, roll_no, subject, mark)
                save_students(students)
                print("Marks updated successfully.")
            except ValueError as error:
                print("Error:", error)

        elif choice == "5":
            roll_no = input("Enter roll number to delete: ")
            if delete_student(students, roll_no):
                save_students(students)
                print("Student record deleted.")
            else:
                print("Student not found.")

        elif choice == "6":
            stats = class_statistics(students)
            if stats["count"] == 0:
                print("No records available for statistics.")
            else:
                print(f"Number of students: {stats['count']}")
                print(f"Class average: {stats['class_average']:.2f}%")
                print(f"Topper: {stats['topper']['name']} ({stats['topper']['roll_no']})")

        elif choice == "7":
            print("Thank you for using Student Marks Management System.")
            break
        else:
            print("Invalid choice. Please select 1 to 7.")

if __name__ == "__main__":
    main()