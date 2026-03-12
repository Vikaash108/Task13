## 1)If – Else Program

Number = int(input( " Enter the number : "))
if Number%2==0:
    print(" Even Number ")
else:
    print(" Odd Number ")

## 2)While Loop Program
i=100
while i<=105:
    print(i)
    i+=1

## 3)For Loop Program
item=[1,2,3,4,5,6]
for i in item[1:6:2]:
    print(i)

## 4)Class and Object Program
class student:

    def get_data(self):
        self.name = input("Enter the name:")

    def show_data(self):
        print("Name :",self.name)

s1=student()
s1.get_data()
s1.show_data()

## 5)Inheritance Program
class Parent:
    def show(self):
        print("This is parent class")

class Child(Parent):
    def display(self):
        print("This is child class")

c1 = Child()
c1.show()
c1.display()

##6)List Program
numbers = [1, 2, 3, 4, 5]

total = 0

for n in numbers:
    total = total + n

print("Sum =", total)


##7)Tuple Program
fruits = ("1) Apple", "2) Banana", "3) Mango", "4) Orange")

for f in fruits:
    print(f)























