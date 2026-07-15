"""
Simple Arithmetic Interpreter

Context-Free Grammar:

expression -> term { ("+" | "-") term }
term       -> factor { "*" factor }
factor     -> INTEGER | "(" expression ")"
INTEGER    -> DIGIT { DIGIT }
DIGIT      -> "0" | "1" | "2" | "3" | "4" |
              "5" | "6" | "7" | "8" | "9"

The parser uses a top-down recursive-descent approach.
"""


class ASTNode:
    """Base class for all abstract syntax tree nodes."""
    pass


class NumberNode(ASTNode):
    """Represents an integer value in the syntax tree."""

    def __init__(self, value):
        self.value = value


class BinaryOpNode(ASTNode):
    """Represents an arithmetic operation with two operands."""

    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class Parser:
    """Parses an arithmetic expression and constructs an AST."""

    def __init__(self, expression):
        # Remove spaces so that they do not affect parsing.
        self.expr = expression.replace(" ", "")
        self.pos = 0

        # Store the character currently being examined.
        self.current_char = self.expr[0] if self.expr else None

    def advance(self):
        """Move to the next character in the expression."""

        self.pos += 1

        if self.pos < len(self.expr):
            self.current_char = self.expr[self.pos]
        else:
            self.current_char = None

    def parse_number(self):
        """
        Parse one or more digits and return a NumberNode.

        Grammar:
        INTEGER -> DIGIT { DIGIT }
        """

        number = ""

        # Continue collecting characters while they are digits.
        while self.current_char is not None and self.current_char.isdigit():
            number += self.current_char
            self.advance()

        return NumberNode(int(number))

    def parse_factor(self):
        """
        Parse an integer or a parenthesized expression.

        Grammar:
        factor -> INTEGER | "(" expression ")"
        """

        # Parse a positive integer.
        if self.current_char is not None and self.current_char.isdigit():
            return self.parse_number()

        # Parse an expression enclosed in parentheses.
        if self.current_char == "(":
            self.advance()  # Consume the opening parenthesis.

            node = self.parse_expression()

            if self.current_char != ")":
                raise ValueError("Missing closing parenthesis")

            self.advance()  # Consume the closing parenthesis.
            return node

        raise ValueError(f"Unexpected character: {self.current_char}")

    def parse_term(self):
        """
        Parse multiplication operations.

        Grammar:
        term -> factor { "*" factor }
        """

        node = self.parse_factor()

        # Multiplication is handled at the term level so that it has
        # higher precedence than addition and subtraction.
        while self.current_char == "*":
            operator = self.current_char
            self.advance()

            right_node = self.parse_factor()
            node = BinaryOpNode(node, operator, right_node)

        return node

    def parse_expression(self):
        """
        Parse addition and subtraction operations.

        Grammar:
        expression -> term { ("+" | "-") term }
        """

        node = self.parse_term()

        # Repeatedly process addition or subtraction operations.
        while self.current_char in ("+", "-"):
            operator = self.current_char
            self.advance()

            right_node = self.parse_term()
            node = BinaryOpNode(node, operator, right_node)

        return node


def evaluate(node):
    """Recursively evaluate an abstract syntax tree."""

    # A NumberNode evaluates directly to its integer value.
    if isinstance(node, NumberNode):
        return node.value

    # A BinaryOpNode requires evaluation of both child nodes.
    if isinstance(node, BinaryOpNode):
        left_value = evaluate(node.left)
        right_value = evaluate(node.right)

        if node.op == "+":
            return left_value + right_value

        if node.op == "-":
            return left_value - right_value

        if node.op == "*":
            return left_value * right_value

        raise ValueError(f"Unsupported operator: {node.op}")

    raise TypeError("Unknown AST node type")


def interpret(expression):
    """Parse and evaluate an arithmetic expression."""

    parser = Parser(expression)
    ast = parser.parse_expression()

    # Confirm that the entire expression was parsed.
    if parser.current_char is not None:
        raise ValueError(
            f"Unexpected character at position {parser.pos}: "
            f"{parser.current_char}"
        )

    return evaluate(ast)


# Test cases
if __name__ == "__main__":
    test_expressions = [
        "42",
        "2 + 3",
        "10 - 4",
        "3 * 7",
        "2 + 3 * 4",
        "(2 + 3) * 4",
        "1 + 2 + 3",
        "10 - 5 - 2",
        "((1 + 2) * 3) - 4"
    ]

    print("Jay Patel")
    print("Arithmetic Interpreter Test")

    for expr in test_expressions:
        try:
            result = interpret(expr)
            print(f"{expr} = {result}")
        except Exception as e:
            print(f"Error interpreting '{expr}': {e}")