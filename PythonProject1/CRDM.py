from typing import Dict, Set

students: Dict[str, Dict[str, Set[str]]] = {}

def add_student(student_id: str, name: str) -> None:
    students[student_id] = {"name": name, "courses": set()}

def add_course(student_id: str, course_code: str) -> None:
    if student_id in students:
        students[student_id]["courses"].add(course_code)

def drop_course(student_id: str, course_code: str) -> None:
    if student_id in students and course_code in students[student_id]["courses"]:
        students[student_id]["courses"].remove(course_code)

# Find common courses between two students
def common_courses(student1: str, student2: str) -> Set[str]:
    return students[student1]["courses"] & students[student2]["courses"]

# List all unique courses
def all_courses() -> Set[str]:
    return set().union(*(s["courses"] for s in students.values()))
# Add students
add_student("S001", "Alice")
add_student("S002", "Bob")

# Register courses
add_course("S001", "CS101")
add_course("S001", "MATH201")
add_course("S002", "CS101")
add_course("S002", "ENG301")

# Drop a course
drop_course("S001", "MATH201")

# Show student records
print(students)

# Find common courses
print("Common:", common_courses("S001", "S002"))

# List all unique courses
print("All Courses:", all_courses())
