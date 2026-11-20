try:
    num = int(input("Enter a number: "))
    result = 50 / num
    print("Result:", result)
except ValueError:
    print("Invalid input: Please enter a valid integer.")
except ZeroDivisionError:
    print("Math error: Cannot divide by zero.")
