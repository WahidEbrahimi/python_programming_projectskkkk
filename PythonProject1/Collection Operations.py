scores = [85, 92, 58, 74, 99, 60, 45, 88, 73, 91]

minimum = min(scores)
maximum = max(scores)
average = sum(scores) / len(scores)

passing_scores = [score for score in scores if score >= 60]

scores_set = set(scores)

students = {
    "S001": "Alice",
    "S002": "Bob",
    "S003": "Charlie",
    "S004": "Diana",
    "S005": "Ethan"
}

search_id = "S003"
result = students.get(search_id, "Not Found")

student_scores = {
    "S001": 85,
    "S002": 92,
    "S003": 58,
    "S004": 74,
    "S005": 99
}

sorted_records = sorted(student_scores.items(), key=lambda x: x[1], reverse=True)

for index, score in enumerate(scores, start=1):
    print(f"Student {index} scored {score}")

ids = ["S001", "S002", "S003", "S004", "S005"]
names = ["Alice", "Bob", "Charlie", "Diana", "Ethan"]

combined = list(zip(ids, names))
