import pandas as pd


def calculate_grade(average):
    """Return a simple letter grade based on average marks."""
    if pd.isna(average):
        return "N/A"
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 40:
        return "D"
    return "F"


def students_to_dataframe(students):
    """Convert student records into a pandas DataFrame with totals and averages."""
    if not students:
        return pd.DataFrame(), []

    rows = []
    subjects = []

    for student in students:
        row = {
            "Roll No": student["roll_no"],
            "Name": student["name"],
        }
        for subject, mark in student["marks"].items():
            row[subject] = mark
            if subject not in subjects:
                subjects.append(subject)
        rows.append(row)

    df = pd.DataFrame(rows)

    if subjects:
        df["Total"] = df[subjects].sum(axis=1)
        df["Average"] = df[subjects].mean(axis=1).round(2)
        df["Grade"] = df["Average"].apply(calculate_grade)
    else:
        df["Total"] = 0
        df["Average"] = 0.0
        df["Grade"] = "N/A"

    return df, subjects


def analyze_performance(students):
    """Return summary statistics for all students, or None if no data exists."""
    df, subjects = students_to_dataframe(students)
    if df.empty:
        return None

    summary = {
        "table": df,
        "subjects": subjects,
        "total_students": len(df),
        "class_average": round(df["Average"].mean(), 2) if subjects else 0.0,
        "topper": df.loc[df["Total"].idxmax()] if subjects else None,
        "lowest": df.loc[df["Total"].idxmin()] if subjects else None,
        "subject_averages": df[subjects].mean().round(2) if subjects else pd.Series(dtype=float),
    }
    return summary
