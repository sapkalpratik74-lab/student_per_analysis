from database import load_students, save_students


def get_all_students():
    """Return all student records."""
    return load_students()


def find_student(roll_no):
    """Find and return a student by roll number, or None if not found."""
    students = load_students()
    for student in students:
        if str(student["roll_no"]) == str(roll_no):
            return student
    return None


def add_student(roll_no, name, marks):
    """Add a new student record if the roll number does not already exist."""
    students = load_students()
    for student in students:
        if str(student["roll_no"]) == str(roll_no):
            return False, f"Student with roll number '{roll_no}' already exists."

    new_student = {
        "roll_no": str(roll_no),
        "name": name,
        "marks": marks,
    }
    students.append(new_student)
    save_students(students)
    return True, "Student added successfully."


def update_student(roll_no, name=None, marks=None):
    """Update an existing student's name and/or marks."""
    students = load_students()
    for student in students:
        if str(student["roll_no"]) == str(roll_no):
            if name is not None:
                student["name"] = name
            if marks is not None:
                student["marks"] = marks
            save_students(students)
            return True, "Student updated successfully."

    return False, f"No student found with roll number '{roll_no}'."


def delete_student(roll_no):
    """Delete a student record by roll number."""
    students = load_students()
    updated_students = [
        student for student in students if str(student["roll_no"]) != str(roll_no)
    ]

    if len(updated_students) == len(students):
        return False, f"No student found with roll number '{roll_no}'."

    save_students(updated_students)
    return True, "Student deleted successfully."
