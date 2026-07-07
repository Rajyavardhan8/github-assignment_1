from fastapi import FastAPI

app = FastAPI()


@app.get('/')
def home():
    return {
        "Message":"Welcome to my first FastAPI Assignment"
    }

@app.get('/about')
def about_me():
    return {
        "Student_Name":"Vansh",
        "Course":"FastAPI",
        "Topic":"First API Assignment",
        "Status":"Learning"
    }

@app.get('/trainer')
def trainer_info():
    return {
        "Name":"Hemanth",
        "Role":"Trainer",
        "Subject":"FastAPI"
    }

@app.get('/courses')
def courses_info():
    return [
        {
            "id":1,
            "Name":"Python Basics",
            "Duration":"2 weeks"
        },
        {
            "id":2,
            "Name":"FastAPI",
            "Duration":"2 weeks"
        },
        {
            "id":3,
            "Name":"SQL Basics",
            "Duration":"1 week"
        }
    ]

@app.get('/students')
def student_info():
    return[
        {
            "id":1,
            "Name":"Vansh",
            "Course":"Python",
            "City":"Jammu"
        },
        {
            "id":2,
            "Name":"Sai",
            "Course":"FastAPI",
            "City":"Kashmir"
        }
    ]


@app.get('/college')
def college_info():
    return{
        "College_Name":"MIET, JAMMU",
        "Location":"Jammu",
        "Department":"Computer Science",
        "Current_Module":"FastAPI Basics"
    }

@app.get('/technologies')
def Technologies_learning():
    return[
        "Python",
        "FastAPI",
        "JSON",
        "HTTP",
        "REST API"
    ]

@app.get('/students/{student_id}')
def get_student_by_id(student_id : int):
    return {
        "student_id":student_id,
        "message":"Learning Dynamic URL's"
    }

@app.get('/courses/{course_id}')
def get_course_by_id(course_id : str):
    return {
        "course":course_id,
        "message":"Just Added Courses !!!"
    }
@app.get('/books/{book_id}/author/{author_id}')
def get_author_book(book_id : int,author_id:int):
    return {
        "Book Id":{book_id},
        "message":"Just See Book ID !!!",
        "Author":{author_id},
        "message1":"Just See Author ID !!!"
    }

@app.get('/students/{student_id}/courses/{course_name}')
def get_author_book(student_id : int,course_name:str):
    return {
        "Student id":{student_id},
        "message":"Just See Student ID !!!",
        "Course":{course_name},
        "message1":"Just See Course Name !!!"
    }