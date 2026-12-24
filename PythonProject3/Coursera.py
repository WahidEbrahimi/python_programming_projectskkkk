def square(x):
    print(x ** 2)

square(3)



def add_two(x):
    x = x + 2
    print(x)

add_two(5)

def power(x, y):
    print(x ** y)
power(2, 3)

# A function is a piece of code that perform a specific task.





number = input("Please input an integer: ")
try:
    number = int(number)
    if (number > 20):
        print("Your input: " + str(number) + " is greater than 20")
    if (number > 10):
        print("Your input: " + str(number) + " is greater than 10")
    if (number > 0):
        print("Your input: " + str(number) + " is greater than 0")
    if (number == 0):
        print("Your input: " + str(number) + " is equal to 0")
    if (number < 0):
        print("Your input: " + str(number) + " is negative")
except ValueError as e:
    print("Your input is not an integer.")




grade = input("Enter your grade: ")
grade = int(grade)
if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
elif grade >= 60:
    print("D")
else:
    print("F")




