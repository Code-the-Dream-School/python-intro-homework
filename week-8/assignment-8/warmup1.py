while True:    
    try:
        num = float(input("Enter a number: "))
        break
    except ValueError as e:
        print("That's not a valid number. Try again.")

print(f"You entered: {num}")