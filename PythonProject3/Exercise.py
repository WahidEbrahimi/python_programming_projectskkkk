"""a = {1: 'sib', 2: 'nak'}
c = {'name' : 'ali', 3: [2, 3 ,4]}
print(a)
print(c)
print(type(a))
print(type(c))



f = {'name': 'ali', 'age': 12}
print(f['name'])
del f['name']
f.clear()
print(f)
print(type(f))


this = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 2020
}
print(this)
print(type(this))
print(len(this))



a = {3, 4, 5 , 6, 8}
b = {4, 5, 9, 8, 2}
print(a|b)
print(a&b)
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a ^ b)


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [n * n for n in numbers ]
even_squares = [n * n
                for n in numbers
                if n % 2 == 0
                ]
odd_squares = [n * n
               for n in numbers
               if n % 2 != 0
               ]
print(squares)
print(even_squares)
print(odd_squares)"""

x = ['cat', 'dog', 'fish']
print('cat' in x)


for i in range(5):
    print(i)


y = 0
while y <= 5:
    if y == 4:
        break
    print(y)
    y +=1


n = 0
for n in range(5):
    if n == 3:
        continue
    print(n, end=' ')



string = 'pasta'
result = ''

for i in range(len(string) -1, -1, -1):
    result += string[i]
print(result)


last = []
for j in range(2):
    for k in range(1, 3):
        last.append(k * j)
print(last)



