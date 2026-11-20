try:
    num = int(input("Enter a number: "))
    result = 50 / num
except ZeroDivisionError:
    print("Cannot Divide by zero")
except ValueError:  # Capital 'V' in ValueError
    print("Enter integer only")
else:
    print("result", result)
finally:
    print("Thank you for using the program")
