class Calculator:
    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b

    def multiply(self, a: float, b: float) -> float:
        return a * b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def calculate(self, a: float, b: float, operation: str) -> float:
        if operation == "add":
            return self.add(a, b)
        elif operation == "subtract":
            return self.subtract(a, b)
        elif operation == "multiply":
            return self.multiply(a, b)
        elif operation == "divide":
            return self.divide(a, b)
        else:
            raise ValueError("Invalid operation type")


if __name__ == "__main__":
    calculator = Calculator()

    # Example usage
    print(f"Addition: {calculator.calculate(10.5, 5.2, 'add')}")
    print(f"Subtraction: {calculator.calculate(10.5, 5.2, 'subtract')}")
    print(f"Multiplication: {calculator.calculate(10.5, 5.2, 'multiply')}")
    print(f"Division: {calculator.calculate(10.5, 5.2, 'divide')}")

    try:
        print(f"Division by zero: {calculator.calculate(10.5, 0, 'divide')}")
    except ValueError as e:
        print(e)