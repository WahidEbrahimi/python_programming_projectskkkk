"""fav_movie = input('what is your favorite movie?')
fav_singer = input('who is your favorite singer?')
favs = "your favorite movie is {} and your favorite singer is {}".format(fav_movie, fav_singer)
print(favs)
age = input('what is your age?')
print(type(age))"""


bill = float(input("How much is the meal?"))
tax = float(input("What is the sale tax (percentage)?"))
tip = float(input("How much is the tip (percentage)?"))

tax_ampunt = (bill * tax) / 100
toatl = bill + tax_ampunt

tip_amount = (toatl * tip) / 100
total = toatl + tip_amount

total = round(total, 2)

print("the total is $", total, sep = '')