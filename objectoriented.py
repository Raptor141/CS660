from collections import Counter

class GradeAnalyzer:

    def __init__(self, grades):
        # Store grades as an object attribute so every method can access them.
        self.grades = grades

    def get_count(self):
        return len(self.grades)

    def get_average(self):
        return sum(self.grades) / len(self.grades)

    # New feature:
    # Calculate the median grade.
    def get_median(self):

        sorted_grades = sorted(self.grades)
        count = len(sorted_grades)

        if count % 2 == 1:
            return sorted_grades[count // 2]

        return (
            sorted_grades[count // 2 - 1] +
            sorted_grades[count // 2]
        ) / 2

    def get_highest(self):
        return max(self.grades)

    def get_lowest(self):
        return min(self.grades)

    def get_pass_rate(self):
        passing_count = sum(
            1 for grade in self.grades if grade >= 70
        )
        return (passing_count / len(self.grades)) * 100

    def get_letter_grade(self, grade):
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

    # New feature:
    # Calculate the number of each letter grade.
    def get_grade_distribution(self):
        return Counter(
            self.get_letter_grade(grade)
            for grade in self.grades
        )

    def print_results(self):

        # Readability Strength:
        # Each responsibility is separated into its own method.

        # Readability Weakness:
        # Using a class introduces extra complexity for a relatively small program.

        print("Grade Analysis Results:")
        print(f"Total students: {self.get_count()}")
        print(f"Average grade: {self.get_average():.1f}")
        print(f"Median grade: {self.get_median():.1f}")
        print(f"Highest grade: {self.get_highest()}")
        print(f"Lowest grade: {self.get_lowest()}")
        print(f"Pass rate: {self.get_pass_rate():.1f}%")
        print(f"Grade distribution: {dict(self.get_grade_distribution())}")

def analyze_grades():

    grades = [85, 92, 78, 96, 88, 73, 91, 87, 94, 82]

    analyzer = GradeAnalyzer(grades)

    analyzer.print_results()

if __name__ == "__main__":
    analyze_grades()