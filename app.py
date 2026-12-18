
import ast
import math
import operator

# ==================================================
#             SMART SCIENTIFIC CALCULATOR
# ==================================================

# ------------------ SETTINGS ----------------------

MAX_EXPRESSION_LENGTH = 200
MAX_POWER = 1000
MAX_FACTORIAL = 1000

history = []


# ------------------ CALCULATOR FUNCTIONS ----------

def factorial(number):

    if number < 0 or not float(number).is_integer():
        raise ValueError(
            "Factorial requires a non-negative whole number."
        )

    if number > MAX_FACTORIAL:
        raise ValueError("Factorial input is too large.")

    return math.factorial(int(number))


def square_root(number):

    if number < 0:
        raise ValueError(
            "Cannot calculate square root of a negative number."
        )

    return math.sqrt(number)


def cube_root(number):

    return math.copysign(abs(number) ** (1 / 3), number)


def percentage(number, rate):

    return number * rate / 100


def percent(number):

    return number / 100


def tangent(number):

    angle = math.radians(number)

    if math.isclose(math.cos(angle), 0, abs_tol=1e-12):
        raise ValueError("Tangent is undefined at this angle.")

    return math.tan(angle)


# ------------------ SCIENTIFIC FUNCTIONS ----------

functions = {

    "sqrt": square_root,
    "cbrt": cube_root,

    "square": lambda x: x ** 2,
    "cube": lambda x: x ** 3,

    "factorial": factorial,

    "log": math.log10,
    "ln": math.log,

    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": tangent,

    "asin": lambda x: math.degrees(math.asin(x)),
    "acos": lambda x: math.degrees(math.acos(x)),
    "atan": lambda x: math.degrees(math.atan(x)),

    "abs": abs,
    "percent": percent,
    "percentage": percentage,

}


# ------------------ CONSTANTS ---------------------

constants = {
    "pi": math.pi,
    "e": math.e,
}


# ------------------ OPERATORS ---------------------

operators = {

    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,

}


# ------------------ FACTORIAL SYMBOL --------------

def convert_factorial(expression):

    while "!" in expression:

        position = expression.find("!")

        if position == 0:
            raise ValueError("Invalid factorial expression.")

        end = position - 1

        if expression[end] == ")":

            balance = 1
            start = end - 1

            while start >= 0 and balance > 0:

                if expression[start] == ")":
                    balance += 1

                elif expression[start] == "(":
                    balance -= 1

                start -= 1

            if balance != 0:
                raise ValueError("Invalid parentheses.")

            start += 1

        else:

            start = end

            while start >= 0 and (
                expression[start].isdigit()
                or expression[start] == "."
            ):

                start -= 1

            start += 1

        operand = expression[start:position]

        if not operand:
            raise ValueError("Invalid factorial expression.")

        expression = (
            expression[:start]
            + "factorial("
            + operand
            + ")"
            + expression[position + 1:]
        )

    return expression


# ------------------ SAFE CALCULATION --------------

def calculate(node):

    # Numbers
    if isinstance(node, ast.Constant):

        if type(node.value) in (int, float):
            return node.value

        raise ValueError("Only numbers are allowed.")

    # Constants such as pi and e
    elif isinstance(node, ast.Name):

        if node.id in constants:
            return constants[node.id]

        raise ValueError("Unknown constant: " + node.id)

    # Mathematical operations
    elif isinstance(node, ast.BinOp):

        operation = type(node.op)

        if operation not in operators:
            raise ValueError("Unsupported operator.")

        left = calculate(node.left)
        right = calculate(node.right)

        if operation == ast.Pow and abs(right) > MAX_POWER:
            raise ValueError("Power is too large.")

        return operators[operation](left, right)

    # Negative and positive numbers
    elif isinstance(node, ast.UnaryOp):

        value = calculate(node.operand)

        if isinstance(node.op, ast.USub):
            return -value

        elif isinstance(node.op, ast.UAdd):
            return value

        raise ValueError("Unsupported operation.")

    # Scientific functions
    elif isinstance(node, ast.Call):

        if not isinstance(node.func, ast.Name):
            raise ValueError("Invalid function.")

        name = node.func.id

        if name not in functions:
            raise ValueError("Unknown function: " + name)

        if node.keywords:
            raise ValueError("Keyword arguments are not allowed.")

        arguments = [calculate(arg) for arg in node.args]

        return functions[name](*arguments)

    # Expressions and parentheses
    elif isinstance(node, ast.Expression):

        return calculate(node.body)

    raise ValueError("Invalid mathematical expression.")


# ------------------ EVALUATE EXPRESSION ------------

def evaluate(expression):

    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise ValueError("Expression is too long.")

    # Make function names case-insensitive
    expression = expression.lower()

    # Allow ^ as a power operator
    expression = expression.replace("^", "**")

    # Convert factorial symbol into a function
    expression = convert_factorial(expression)

    # Parse mathematical expression
    tree = ast.parse(expression, mode="eval")

    result = calculate(tree)

    # Prevent complex number results
    if isinstance(result, complex):
        raise ValueError("Result is not a real number.")

    # Check for infinity or invalid floating-point results
    if isinstance(result, float) and not math.isfinite(result):
        raise ValueError("Result is outside the supported range.")

    # Round decimal results
    if isinstance(result, float):
        result = round(result, 10)

    return result


# ==================================================
#                   DISPLAY HELP
# ==================================================

def show_help():

    print("""
========== CALCULATOR HELP ==========

BASIC OPERATIONS

Addition:             10 + 5
Subtraction:          10 - 5
Multiplication:       10 * 5
Division:             10 / 5
Modulus:              10 % 3
Power:                2 ^ 3

SQUARE AND ROOTS

Square:               square(5)
Cube:                 cube(3)
Square root:          sqrt(25)
Cube root:            cbrt(27)

FACTORIAL

Factorial:            5!
Alternative:          factorial(5)

PERCENTAGE

Percentage:           percentage(200, 15)
Percent value:        percent(20)

LOGARITHMS

Logarithm:            log(100)
Natural logarithm:    ln(e)

TRIGONOMETRY (DEGREES)

Sine:                 sin(30)
Cosine:               cos(60)
Tangent:              tan(45)

INVERSE TRIGONOMETRY

asin(0.5)
acos(0.5)
atan(1)

CONSTANTS

Pi:                   pi
Euler's number:       e

PARENTHESES

(10 + 5) * 2

OTHER COMMANDS

history               View calculation history
clear                 Clear calculation history
help                  Display help
exit                  Close calculator

=====================================
""")


# ==================================================
#                   MAIN PROGRAM
# ==================================================

def main():

    print("\n")
    print("======================================")
    print("       SMART SCIENTIFIC CALCULATOR")
    print("======================================")

    print("Enter 'help' to see all features.")
    print("Enter 'exit' to close the calculator.")

    while True:

        # Input and Ctrl+C handling
        try:
            expression = input("\nEnter calculation: ").strip()

        except KeyboardInterrupt:
            print("\n\nCalculator closed by user.")
            break

        # Exit
        if expression.lower() == "exit":

            print("\nThank you for using Smart Calculator!")
            break

        # Help
        elif expression.lower() == "help":

            show_help()
            continue

        # History
        elif expression.lower() == "history":

            if history:

                print("\n========== HISTORY ==========")

                for number, item in enumerate(history, start=1):
                    print(f"{number}. {item}")

            else:

                print("No calculations yet.")

            continue

        # Clear history
        elif expression.lower() == "clear":

            history.clear()
            print("Calculation history cleared.")
            continue

        # Empty input
        elif not expression:

            continue

        # Calculate
        try:

            result = evaluate(expression)

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            print("\nResult:", result)

            history.append(f"{expression} = {result}")

        except ZeroDivisionError:

            print("Error: Cannot divide by zero.")

        except ValueError as error:

            if "math domain error" in str(error).lower():
                print("Error: Number is outside the function's domain.")

            else:
                print("Error:", error)

        except (TypeError, OverflowError):

            print("Error: Invalid calculation or unsupported value.")

        except (SyntaxError, RecursionError):

            print("Error: Invalid mathematical expression.")

        except Exception:

            print("Error: Something went wrong. Check your expression.")


# ------------------ START PROGRAM -----------------

if __name__ == "__main__":
    main()
