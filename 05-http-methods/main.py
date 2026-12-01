from fastapi import FastAPI
import json

app = FastAPI()

# there are 4 main HTTP methods: GET, POST, PUT, DELETE
# already we covered GET method in the 04-path-parameters/main.py file..

# load data from the data.json file..
with open("data.json", 'r') as f:
    students = json.load(f)



# get all the students from the data.json file..
@app.get("/students")
def get_students():
    return students


# create a new student in the data.json file..
@app.post("/students")
def create_student(student: dict):

    # Check if the student ID already exists.
    for existing_student in students:
        if existing_student["id"] == student["id"]:
            return {"message": "Student ID already exists!"}

    # Add the new student to the students list.
    students.append(student)

    # Open the JSON file in write mode.
    with open("data.json", "w") as f:

        # Save the updated students list to the JSON file.
        # indent=4 makes the JSON data easy to read.
        json.dump(students, f, indent=4)

    # Return a success message.
    return {"message": "Student created successfully!"}


# update an existing student in the data.json file..
@app.put("/students/{student_id}")
def update_student(student_id: int, student: dict):
    # Find the student with the given ID.
    for existing_student in students:
        if existing_student["id"] == student_id:
            # Update the student's information.
            existing_student.update(student)

            # Open the JSON file in write mode.
            with open("data.json", "w") as f:
                # Save the updated students list to the JSON file.
                json.dump(students, f, indent=4)

            # Return a success message.
            return {"message": "Student updated successfully!"}

    # if ID not found, return an error message.
    return {"message": "Student not found!"}



# delete an existing student from the data.json file..
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    
    # Find the student with the given ID.
    for existing_student in students:

        if existing_student["id"] == student_id:

            # Remove the student from the list.
            students.remove(existing_student)

            # Open the JSON file in write mode.
            with open("data.json", "w") as f:
                # Save the updated students list to the JSON file.
                json.dump(students, f, indent=4)

            # Return a success message.
            return {"message": "Student deleted successfully!"}

    # if ID not found, return an error message.
    return {"message": "Student not found!"}