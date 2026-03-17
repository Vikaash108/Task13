class AgeError(Exception):   # inherit from Exception
    def __init__(self, msg):
        self.msg = msg

try:
    age = int(input("Enter your age: "))

    if age < 18:
        e = AgeError("You are not eligible to vote")
        print("Exception:", e.msg)
    else:
        print("You are eligible to vote")

except ValueError:
    print("Please enter numbers only")

finally:
    print("Program finished")
