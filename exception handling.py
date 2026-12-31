try:
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))

    c = a / b

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

except ValueError:
    print("Error: Please enter a valid number")

else:
    print("your answer is: ",c)

finally:
    print("     Program execution completed     ")
