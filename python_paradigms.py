"""
File: python_paradigms.py
Author: Jay Patel

Programming Paradigm Comparison

Problem:
Given a list of integers, filter out all even numbers,
square the remaining odd numbers, and return the result
as a new list.
"""

# Sample list of integers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# ==========================================================
# IMPERATIVE APPROACH
# ==========================================================

def imperative_solution(numbers):
    # Imperative programming focuses on step-by-step instructions
    # and changes program state using variables and loops.

    result = []

    # Process each number one at a time.
    for number in numbers:

        # Decision: keep only odd numbers.
        if number % 2 != 0:

            # Square the odd number and store it.
            result.append(number ** 2)

    return result


# ==========================================================
# OBJECT-ORIENTED APPROACH
# ==========================================================

class NumberProcessor:
    # Object-oriented programming groups data and behavior
    # inside a class.

    def __init__(self, numbers):
        # Store the list as an object attribute.
        self.numbers = numbers

    def process_numbers(self):
        # This method contains the processing behavior.
        result = []

        for number in self.numbers:
            if number % 2 != 0:
                result.append(number ** 2)

        return result


# ==========================================================
# FUNCTIONAL APPROACH
# ==========================================================

def functional_solution(numbers):
    # Functional programming uses functions to transform data
    # without manually modifying program state.

    # filter() keeps only odd numbers.
    odd_numbers = filter(lambda number: number % 2 != 0, numbers)

    # map() squares each remaining number.
    squared_numbers = map(lambda number: number ** 2, odd_numbers)

    # Return a new list.
    return list(squared_numbers)


# ==========================================================
# PROGRAM OUTPUT
# ==========================================================

print("Original List:")
print(numbers)

print("\nImperative Result:")
print(imperative_solution(numbers))

processor = NumberProcessor(numbers)

print("\nObject-Oriented Result:")
print(processor.process_numbers())

print("\nFunctional Result:")
print(functional_solution(numbers))