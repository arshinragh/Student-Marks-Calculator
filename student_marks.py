"""Calculate total marks, average marks, and grade for three subjects."""

SUBJECTS = ("Mathematics", "Python", "Chemistry")
MIN_MARKS = 0.0
MAX_MARKS = 100.0


def read_mark(subject):
    """Prompt until the user enters a valid mark between 0 and 100."""
    while True:
        raw_value = input(f"Enter marks for {subject} (0-100): ").strip()

        try:
            mark = float(raw_value)
        except ValueError:
            print("Invalid input. Please enter a number (e.g. 85 or 85.5).")
            continue

        if not MIN_MARKS <= mark <= MAX_MARKS:
            print(f"Marks must be between {MIN_MARKS:g} and {MAX_MARKS:g}.")
            continue

        return mark


def calculate_grade(average):
    """Return the grade based on the average marks."""
    if average >= 80:
        return "A"
    if average >= 60:
        return "B"
    return "C"


def format_result(total, average, grade):
    """Build a clearly formatted result block."""
    return (
        "\n--- Result ---\n"
        f"Total Marks : {total:g}\n"
        f"Average Marks: {average:.2f}\n"
        f"Grade        : {grade}"
    )


def main():
    marks = [read_mark(subject) for subject in SUBJECTS]

    total = sum(marks)
    average = total / len(marks)
    grade = calculate_grade(average)

    print(format_result(total, average, grade))


if __name__ == "__main__":
    main()
