def analyze_grades():
    grades = [85, 92, 78, 96, 88, 73, 91, 87, 94, 82]

    total = 0
    count = 0
    highest = grades[0]
    lowest = grades[0]
    passing_count = 0

    # Readability Strength:
    # Variables clearly show what each value represents.

    # Readability Weakness:
    # Nearly all logic is contained in one large function.

    grade_distribution = {
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "F": 0
    }

    for grade in grades:

        # Update running totals
        total += grade
        count += 1

        # Update highest grade
        if grade > highest:
            highest = grade

        # Update lowest grade
        if grade < lowest:
            lowest = grade

        # Count passing students
        if grade >= 70:
            passing_count += 1

        # New feature:
        # Count the number of each letter grade.
        if grade >= 90:
            grade_distribution["A"] += 1
        elif grade >= 80:
            grade_distribution["B"] += 1
        elif grade >= 70:
            grade_distribution["C"] += 1
        elif grade >= 60:
            grade_distribution["D"] += 1
        else:
            grade_distribution["F"] += 1

    average = total / count
    pass_rate = (passing_count / count) * 100

    # New feature:
    # Calculate the median grade.
    sorted_grades = sorted(grades)

    if count % 2 == 1:
        median = sorted_grades[count // 2]
    else:
        median = (
            sorted_grades[count // 2 - 1] +
            sorted_grades[count // 2]
        ) / 2

    print("Grade Analysis Results:")
    print(f"Total students: {count}")
    print(f"Average grade: {average:.1f}")
    print(f"Median grade: {median:.1f}")
    print(f"Highest grade: {highest}")
    print(f"Lowest grade: {lowest}")
    print(f"Pass rate: {pass_rate:.1f}%")
    print(f"Grade distribution: {grade_distribution}")

if __name__ == "__main__":
    analyze_grades()