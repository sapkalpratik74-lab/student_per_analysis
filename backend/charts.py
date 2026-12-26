import matplotlib.pyplot as plt

from backend.analysis import students_to_dataframe


def plot_student_averages(students):
    """Show a bar chart comparing each student's average marks."""
    df, subjects = students_to_dataframe(students)
    if df.empty or not subjects:
        print("No marks data available to plot.")
        return

    plt.figure(figsize=(8, 5))
    plt.bar(df["Name"], df["Average"], color="steelblue")
    plt.title("Student Average Marks")
    plt.xlabel("Student")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()


def plot_subject_averages(students):
    """Show a bar chart of average marks for each subject."""
    df, subjects = students_to_dataframe(students)
    if df.empty or not subjects:
        print("No marks data available to plot.")
        return

    subject_avg = df[subjects].mean()

    plt.figure(figsize=(8, 5))
    plt.bar(subject_avg.index, subject_avg.values, color="seagreen")
    plt.title("Subject-wise Average Marks")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()


def plot_single_student(students, roll_no):
    """Show a bar chart of one student's marks across subjects."""
    student = None
    for item in students:
        if str(item["roll_no"]) == str(roll_no):
            student = item
            break

    if student is None:
        print(f"No student found with roll number '{roll_no}'.")
        return

    marks = student.get("marks", {})
    if not marks:
        print("This student has no marks recorded.")
        return

    plt.figure(figsize=(8, 5))
    plt.bar(marks.keys(), marks.values(), color="coral")
    plt.title(f"Marks for {student['name']} (Roll No: {student['roll_no']})")
    plt.xlabel("Subject")
    plt.ylabel("Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()
