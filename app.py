from backend.analysis import analyze_performance
from backend.charts import (
    plot_single_student,
    plot_student_averages,
    plot_subject_averages,
)
from backend.student import (
    add_student,
    delete_student,
    find_student,
    get_all_students,
    update_student,
)


def input_marks():
    """Collect subject names and marks (0-100) from the user."""
    while True:
        try:
            count = int(input("How many subjects? ").strip())
            if count <= 0:
                print("Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Invalid number. Please try again.")

    marks = {}
    for i in range(1, count + 1):
        while True:
            subject = input(f"Enter subject {i} name: ").strip()
            if not subject:
                print("Subject name cannot be empty.")
                continue
            break

        while True:
            try:
                score = float(input(f"Enter marks for {subject} (0-100): ").strip())
                if 0 <= score <= 100:
                    marks[subject] = int(score) if score.is_integer() else score
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    return marks


def handle_add_student():
    roll_no = input("Enter roll number: ").strip()
    name = input("Enter student name: ").strip()
    if not roll_no or not name:
        print("Roll number and name cannot be empty.")
        return

    marks = input_marks()
    success, message = add_student(roll_no, name, marks)
    print(message)


def handle_view_students():
    students = get_all_students()
    if not students:
        print("No students found. Add data first or update data/students.json.")
        return

    print("\n--- All Students ---")
    for student in students:
        marks_str = ", ".join(f"{subj}: {mark}" for subj, mark in student["marks"].items())
        print(f"Roll No: {student['roll_no']} | Name: {student['name']} | Marks: {marks_str}")


def handle_search_student():
    roll_no = input("Enter roll number to search: ").strip()
    student = find_student(roll_no)
    if student is None:
        print(f"No student found with roll number '{roll_no}'.")
        return

    print(f"\nRoll No: {student['roll_no']}")
    print(f"Name: {student['name']}")
    print("Marks:")
    for subject, mark in student["marks"].items():
        print(f"  {subject}: {mark}")


def handle_update_student():
    roll_no = input("Enter roll number to update: ").strip()
    student = find_student(roll_no)
    if student is None:
        print(f"No student found with roll number '{roll_no}'.")
        return

    new_name = input(f"Enter new name (leave blank to keep '{student['name']}'): ").strip()
    name_to_save = new_name if new_name else None

    change_marks = input("Do you want to re-enter marks? (y/n): ").strip().lower()
    marks_to_save = input_marks() if change_marks == "y" else None

    success, message = update_student(roll_no, name=name_to_save, marks=marks_to_save)
    print(message)


def handle_delete_student():
    roll_no = input("Enter roll number to delete: ").strip()
    success, message = delete_student(roll_no)
    print(message)


def handle_analysis():
    students = get_all_students()
    summary = analyze_performance(students)
    if summary is None:
        print("No data available for analysis.")
        return

    print("\n--- Performance Table ---")
    print(summary["table"].to_string(index=False))

    print("\n--- Class Summary ---")
    print(f"Total Students: {summary['total_students']}")
    print(f"Class Average: {summary['class_average']}")

    if summary["topper"] is not None:
        topper = summary["topper"]
        print(f"Topper: {topper['Name']} (Roll No: {topper['Roll No']}, Total: {topper['Total']})")

    if summary["lowest"] is not None:
        lowest = summary["lowest"]
        print(f"Lowest Scorer: {lowest['Name']} (Roll No: {lowest['Roll No']}, Total: {lowest['Total']})")

    if not summary["subject_averages"].empty:
        print("\n--- Subject Averages ---")
        for subject, avg in summary["subject_averages"].items():
            print(f"{subject}: {avg}")


def handle_charts():
    students = get_all_students()
    if not students:
        print("No data available to plot.")
        return

    print("\n--- Charts Menu ---")
    print("1. Student Average Marks")
    print("2. Subject-wise Average Marks")
    print("3. Single Student Marks")
    choice = input("Choose a chart (1-3): ").strip()

    if choice == "1":
        plot_student_averages(students)
    elif choice == "2":
        plot_subject_averages(students)
    elif choice == "3":
        roll_no = input("Enter roll number: ").strip()
        plot_single_student(students, roll_no)
    else:
        print("Invalid chart option.")


def main():
    while True:
        print("\n=== Student Performance Analysis ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Performance Analysis")
        print("7. Show Charts")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            handle_add_student()
        elif choice == "2":
            handle_view_students()
        elif choice == "3":
            handle_search_student()
        elif choice == "4":
            handle_update_student()
        elif choice == "5":
            handle_delete_student()
        elif choice == "6":
            handle_analysis()
        elif choice == "7":
            handle_charts()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
