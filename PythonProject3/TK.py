"""age = 20
if age >= 18:
    print("You are old enough")

number = int(input("Enter a number: "))
result = 100 / number
print(result)


price = 200
quantity = 3
total = price * quantity
print(total)"""


"""try:
    a = int(input("A: "))
    b = int(input("B: "))
    print(a / b)

except ZeroDivisionError:
    print("You cannot divide by zero")"""



import datetime
now = datetime.datetime.now()
x = datetime.datetime.now()
print(x)
print(now.day)
print(now.month)
print(now.year)
print(x.year)
print(x.strftime("%A"))



