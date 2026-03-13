'''
write a own program for each concepts below   [ marks 30 ]

     1. if else

     2. match case

     3. while loop

     4. for loop

     5. list datatype [ write some data and display the data ]

     6. function with parameter and with return type
'''
##1. If Else Program
num = int(input("Enter a number: "))

if num >= 0:
    print("Number is Positive")
else:
    print("Number is Negative")

##2. Match Case Program
day = int(input("Enter day number (1-3): "))

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid day")

##3. While Loop Program
i = 1

while i <= 5:
    print(i)
    i = i + 1

##4. For Loop Program
for i in range(1,10,2):
    print(i)

##5.List Data Type Program
students = ["Arun", "Bala", "Chitra", "Deepa"]

print("Student List:")

for name in students:
    print(name)

##6.Function with Parameter and Return Type
def add(a, b):
    result = a + b
    return result

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

ans = add(x, y)

print("Addition =", ans)
