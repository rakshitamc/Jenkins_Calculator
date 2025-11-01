import sys

def calculate(a, b, operator):
    a = float(a)
    b = float(b)
    if operator == '+':
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Invalid operator"

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python calculator.py <num1> <num2> <operator>")
    else:
        _, num1, num2, operator = sys.argv
        result = calculate(num1, num2, operator)
        print(f"Result: {result}")
