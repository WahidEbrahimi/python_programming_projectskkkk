
student = {
    "name": "Wahid",
    "age": 20,
    "city": "Kabul"
}

print(student["name"])

with open("info.txt", "w") as file:
    file.write("Hello, I am a student in Kabul University.")

with open("info.txt", "r") as file:
    print(file.read())