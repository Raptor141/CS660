def example_1():
    x = "outer"

    def inner():
        # inner() uses the x from its enclosing scope.
        print(f"Inner sees: {x}")

    inner()
    print(f"Outer has: {x}")


def example_2():
    x = 10

    def middle():
        # This x shadows the outer x.
        x = 20

        def inner():
            # Python uses the nearest enclosing scope.
            print(f"Inner sees: {x}")

        inner()
        print(f"Middle has: {x}")

    middle()
    print(f"Outer has: {x}")


def example_3():
    count = 0

    def increment():
        # nonlocal allows modification of the enclosing variable.
        nonlocal count
        count += 1
        return count

    def get_counter():
        def counter():
            return increment()
        return counter

    my_counter = get_counter()

    print(my_counter())
    print(my_counter())
    print(count)


def example_4():
    name = "global"

    def outer():
        name = "outer"

        def inner():
            # Local variable shadows the outer variables.
            name = "inner"
            print(f"Inner: {name}")

        inner()
        print(f"Outer: {name}")

    outer()
    print(f"Global: {name}")


# -----------------------------
# Lexical Scoping Demonstration
# -----------------------------
def lexical_demo():
    value = "outer"

    def display():
        # Lexical scoping uses the variable where the function was defined.
        print(f"Lexical scope: {value}")

    def caller():
        value = "caller"
        display()
        print(f"Caller value: {value}")

    caller()


# ---------------------------------
# Simulated Dynamic Scoping Example
# ---------------------------------
def dynamic_demo():
    def display(environment):
        # Simulates dynamic scoping by using the caller's environment.
        print(f"Dynamic scope: {environment['value']}")

    def caller():
        environment = {"value": "caller"}
        display(environment)

    caller()


if __name__ == "__main__":
    print("Example 1:")
    example_1()

    print("\nExample 2:")
    example_2()

    print("\nExample 3:")
    example_3()

    print("\nExample 4:")
    example_4()

    print("\nLexical Scoping Demo:")
    lexical_demo()

    print("\nSimulated Dynamic Scoping Demo:")
    dynamic_demo()