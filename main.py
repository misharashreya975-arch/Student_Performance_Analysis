# performance_analysis.py

from statistics import mean

# Adjust these thresholds to match your group's grading policy.
GRADE_SCALE = [
    (90, "A"),
    (80, "B"),
    (70, "C"),
    (60, "D"),
    (0, "F"),
]

PASS_MARK = 40
WEAK_SUBJECT_THRESHOLD = 50


def calculate_average(marks):
    """Return the average of a list of marks, or None if there are no marks."""
    if not marks:
        return None

    if any(not isinstance(mark, (int, float)) or isinstance(mark, bool)
           or not 0 <= mark <= 100 for mark in marks):
        raise ValueError("Marks must be numbers from 0 to 100.")

    return mean(marks)


def calculate_grade(average):
    """Convert an average mark (0–100) to a letter grade."""
    if not isinstance(average, (int, float)) or isinstance(average, bool):
        raise ValueError("Average must be a number from 0 to 100.")
    if not 0 <= average <= 100:
        raise ValueError("Average must be from 0 to 100.")

    for minimum, grade in GRADE_SCALE:
        if average >= minimum:
            return grade


def find_weak_subjects(subject_marks, threshold=WEAK_SUBJECT_THRESHOLD):
    """
    Return subjects whose average is below threshold or whose latest mark
    is below the pass mark.

    subject_marks format:
    {
        "Math": [55, 42, 48],
        "Science": [82, 76]
    }
    """
    weak = []

    for subject, marks in subject_marks.items():
        average = calculate_average(marks)
        if average is None:
            continue

        if average < threshold or min(marks) < PASS_MARK:
            weak.append({
                "subject": subject,
                "average": round(average, 2),
                "reason": "Below pass mark" if min(marks) < PASS_MARK
                          else f"Average below {threshold}",
            })

    return weak


def analyze_student(subject_marks):
    """Calculate per-subject averages and grades, overall average and weak areas."""
    subject_averages = {}
    subject_grades = {}

    for subject, marks in subject_marks.items():
        average = calculate_average(marks)
        if average is not None:
            subject_averages[subject] = round(average, 2)
            subject_grades[subject] = calculate_grade(average)

    all_marks = [
        mark
        for marks in subject_marks.values()
        for mark in marks
    ]

    overall_average = calculate_average(all_marks)

    return {
        "subject_averages": subject_averages,
        "subject_grades": subject_grades,
        "overall_average": round(overall_average, 2) if overall_average is not None else None,
        "overall_grade": calculate_grade(overall_average) if overall_average is not None else None,
        "weak_subjects": find_weak_subjects(subject_marks),
    }


if __name__ == "__main__":
    marks = {
        "Math": [55, 42, 48],
        "Science": [82, 76, 88],
        "English": [61, 58, 65],
    }

    report = analyze_student(marks)

    print("Subject averages:", report["subject_averages"])
    print("Subject grades:", report["subject_grades"])
    print("Overall average:", report["overall_average"])
    print("Overall grade:", report["overall_grade"])
    print("Subjects needing support:", report["weak_subjects"])