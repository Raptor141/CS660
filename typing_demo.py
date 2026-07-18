# typing_demo.py
#
# Python uses dynamic typing. Variable types are assigned at runtime,
# and the same variable can later reference a different type.


def valid_typing_example():
    value = 10
    print(f"Initial value: {value}, type: {type(value).__name__}")

    # Python allows the variable to reference a different type.
    value = "ten"
    print(f"Updated value: {value}, type: {type(value).__name__}")


def type_mismatch_example():
    number = 10
    text = "5"

    print(f"number type: {type(number).__name__}")
    print(f"text type: {type(text).__name__}")

    try:
        # This causes a runtime TypeError because Python cannot
        # directly add an integer and a string.
        result = number + text
        print(result)

    except TypeError as error:
        # The interpreter reports the mismatch when this line executes.
        print(f"Type mismatch error: {error}")


def corrected_example():
    number = 10
    text = "5"

    # Convert the string to an integer before performing addition.
    converted_text = int(text)
    result = number + converted_text

    print(f"Corrected result: {result}")
    print(f"Result type: {type(result).__name__}")


def another_mismatch_example():
    age = 25

    try:
        # A number cannot be joined directly to a string.
        message = "Age: " + age
        print(message)

    except TypeError as error:
        print(f"Type mismatch error: {error}")


def another_corrected_example():
    age = 25

    # Convert the integer to a string before concatenation.
    message = "Age: " + str(age)
    print(f"Corrected message: {message}")


if __name__ == "__main__":
    print("Valid Dynamic Typing Example:")
    valid_typing_example()

    print("\nType Mismatch Example:")
    type_mismatch_example()

    print("\nCorrected Type Example:")
    corrected_example()

    print("\nSecond Type Mismatch Example:")
    another_mismatch_example()

    print("\nSecond Corrected Example:")
    another_corrected_example()