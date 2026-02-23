from fastapi import FastAPI
from studentmodel import Student

app = FastAPI()

student=[
    Student(name="Rahul",age=22,grade="A",id=1),
    Student(name="Gulu",age=22,grade="A",id=2),
    Student(name="Bihan",age=22,grade="A",id=3),
    Student(name="Swarnil",age=22,grade="A",id=4),
]
   
@app.get("/student")
def get_student():
    return student

@app.post("/student")
def add_student(stu:Student):
    student.append(stu)
    return student

@app.get("/student/{id}")
def find_student(id: int):
    for s in student:
        if s.id == id:
            return s
        
    return "Student not found"

@app.put("/student")   
def update_student(id: int, stu: Student):
    for s in student:
        if s.id == id:
            s.name = stu.name
            s.age = stu.age
            s.grade = stu.grade
            return s
        
    return "Student not found"

@app.delete("/student")
def delete_student(id: int):
    for s in student:
        if s.id == id:
            student.remove(s)
            return "Student deleted successfully"
        
    return "Student not found"
