from fastapi import FastAPI
import json

app = FastAPI()

# here we load the data from the data.json file..
with open("data.json", 'r') as f:
    students = json.load(f)


# data.json file name
# 'r' means read mode, we are reading the data from the file.
# f is the alias for the file.
# students is a variable that stores the data from the data.json file.



# this is out root endpoint..
@app.get("/")
def root():
    return {"message": "FastAPI server is running!"}



# here we get all the students from the data.json
@app.get("/students")
def get_students():
    return students

# /students  is the URL path of this endpoint.
# get_students() is the function.
# here we return only the students data.




# query parameters..
@app.get("/students/query")
def get_students_by_query(department: str = None, city: str = None):

    # akta empty list create kortechi match kora student gula store korar jonno.
    result = []

    # students list er moddhe loop chaliye sob student check korbo.
    for student in students:

        # jodi query te department thake and student er department er sathe na mille skip korbo.
        if department and student['department'] != department:
            continue


        # jodi query te city thake and student er city er sathe na mille skip korbo.
        if city and student['city'] != city:
            continue

        # jodi sob condition match kore then student ke result list e add korbo.
        result.append(student)

    # shesh a result list ta return korbo.
    return result










# get a student by id.
@app.get("/students/{student_id}")
def get_student_by_id(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found!"}



# /students/{student_id} is the URL path of this endpoint.
# student_id is a path parameter and :int is type hint.
# path parameters and function parameters must be the same name.
# here we using for loop and when data get one by one then we check if the student_id == student["id"] then we return it.
# if not matched the id after completing the loop then we return the message "Student not found!".




