balance = 10000
try:
    amount = float(input("Enter a Withdrawal Amount: "))
    if amount <= 0:
        raise ValueError("Amt must be +ve")
    if amount > balance:
        raise ValueError("Insufficient amt")
    balance -= amount
    
except ValueError as e:
    print(e)
except Exception as e:
    print(e)

else:
    print("Success")
    print("Balance", balance)

finally:
    print("Transcation completed")