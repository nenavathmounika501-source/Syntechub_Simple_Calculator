def calculator():
    while True:
        print("\n--- SIMPLE CALCULATOR ---")
        print("Enter clear to reset")
        print("Enter exit to close")

        num1 = input("Enter first number: ")

        if num1 == "exit":
            print("Calculator closed!")
            break

        if num1 == "clear":
            continue

        operator = input("Enter operator (+, -, *, /): ")

        if operator == "exit":
            break

        if operator == "clear":
            continue

        num2 = input("Enter second number: ")

        try:
            num1 = float(num1)
            num2 = float(num2)

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("Cannot divide by zero!")
                    continue
                result = num1 / num2
            else:
                print("Invalid operator!")
                continue

            print("Result:", result)

        except ValueError:
            print("Please enter valid numbers!")


calculator()