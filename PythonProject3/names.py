names = [
    "Ahamd is studing a programming languages at Kabul university. \n",
    "Ali is working with his father in the afternoon. \n",
    "Sara is cooking with his Mom. \n",
]

with open("student.txt",
          'w',
          encoding="utf-8"
          ) as file:
    file.writelines(names)