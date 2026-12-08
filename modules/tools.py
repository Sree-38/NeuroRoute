
import ast
import operator


# Supported mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg
}


def calculate_expression(expression):
    """
    Safely evaluates a mathematical expression.
    Supports numbers, brackets and basic arithmetic.
    """

    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):

            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            elif isinstance(node, ast.Constant):
                if type(node.value) in (int, float):
                    return node.value
                raise ValueError("Only numbers are allowed.")

            elif isinstance(node, ast.BinOp):
                operation = OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported operation.")

                left = evaluate(node.left)
                right = evaluate(node.right)

                # Prevent excessively large calculations
                if abs(left) > 1e12 or abs(right) > 1e12:
                    raise ValueError("Number is too large.")

                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent is too large.")

                result = operation(left, right)

                if isinstance(result, (int, float)):
                    if abs(result) > 1e100:
                        raise ValueError("Result is too large.")

                return result

            elif isinstance(node, ast.UnaryOp):
                operation = OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported operation.")

                return operation(evaluate(node.operand))

            else:
                raise ValueError("Invalid mathematical expression.")

        return evaluate(tree)

    except (SyntaxError, ZeroDivisionError, OverflowError, TypeError) as error:
        raise ValueError(f"Calculation failed: {error}")
