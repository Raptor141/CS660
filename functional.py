from functools import reduce
from collections import Counter

# Readability Strength:
# Small reusable functions make each calculation easy to identify.
# Readability Weakness:
# Heavy use of lambda expressions can make debugging more difficult.

calculate_count = len
calculate_sum = sum
calculate_average = lambda grades: sum(grades) / len(grades)
find_maximum = lambda grades: reduce(max, grades)
find_minimum = lambda grades: reduce(min, grades)

# New feature: Calculate the median grade
calculate_median = lambda grades: (
    sorted(grades)[len(grades) // 2]
    if len(grades) % 2 == 1
    else (
        sorted(grades)[len(grades) // 2 - 1] +
        sorted(grades)[len(grades) // 2]
    ) / 2
)

def get_letter_grade(grade):
    if grade >= 90:
        return "A"
    elif grade >= 80:
        return "B"
    elif grade >= 70:
        return "C"
    elif grade >= 60:
        return "D"
    else:
        return "F"

# New feature: Count each letter grade
calculate_grade_distribution = lambda grades: Counter(map(get_letter_grade, grades))

is_passing = lambda grade: grade >= 70
count_passing = lambda grades: len(list(filter(is_passing, grades)))
calculate_pass_rate = lambda grades: (count_passing(grades) / len(grades)) * 100

def create_analysis_functions():
    return [
        lambda grades: f"Total students: {calculate_count(grades)}",
        lambda grades: f"Average grade: {calculate_average(grades):.1f}",
        lambda grades: f"Median grade: {calculate_median(grades):.1f}",
        lambda grades: f"Highest grade: {find_maximum(grades)}",
        lambda grades: f"Lowest grade: {find_minimum(grades)}",
        lambda grades: f"Pass rate: {calculate_pass_rate(grades):.1f}%",
        lambda grades: f"Grade distribution: {dict(calculate_grade_distribution(grades))}"
    ]

def generate_report(grades):
    # Functional approach: apply each analysis function to the same dataset.
    analysis_functions = create_analysis_functions()
    return list(map(lambda func: func(grades), analysis_functions))

def print_report(report_lines):
    print("Grade Analysis Results:")
    list(map(print, report_lines))

def analyze_grades():
    grades = [85, 92, 78, 96, 88, 73, 91, 87, 94, 82]

    report = generate_report(grades)

    print_report(report)

if __name__ == "__main__":
    analyze_grades()