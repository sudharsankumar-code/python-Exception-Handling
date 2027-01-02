class AgeError(Exception):
    pass

class NameError(Exception):
    pass

try:
    name = input("Enter your name: ")

    if not name.isalpha():
        raise NameError("Please enter characters only for your name.")

    age = int(input("Enter your age: "))
    qualification=input("Enter your qualification: ")
    number=int(input("Enter your phone number: "))

    if age < 18:
        raise AgeError("You can't register because you are not 18 years old.")

    print("\nRegistration Successful!")
    print("Name:", name)
    print("Age:", age)
    print("Qualification:",qualification)
    print("phone number:",number)

except AgeError as e:
    print("Age Error:", e)

except NameError as e:
    print("Name Error:", e)

except ValueError:
    print("Value Error: Please enter a valid integer for age.")

except TypeError:
    print("Type Error occurred!")

except ZeroDivisionError:
    print("Cannot divide by zero!")

except Exception as e:
    print("Other Error:", e)

else:
    print("You are eligible for employment registration.")

finally:
    print("Thank you for visiting the Employment Office.")
