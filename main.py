from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first FastAPI assignment"
    }

@app.get("/about")
def about():
    return {
            "student_name": "Hardik Padha",
            "course": "FastAPI",
            "topic": "First API Assignment",
            "status": "Learning"
        }
    
@app.get("/trainer")
def trainer():
    return {
        "name": "Hemanth",
        "role": "Trainer",
        "subject": "FastAPI"
    }

@app.get("/courses")
def courses():
    return{
        "courses": [
            { 
                "id": 1, 
                "name": "Python Basics", 
                "duration": "1 week" 
            },
            { 
                "id": 2, 
                "name": "FastAPI", 
                "duration": "2 weeks" 
            },
            { 
                "id": 3, 
                "name": "SQL Basics", 
                "duration": "1 week" 
            }
        ]
    }

@app.get("/students")
def students():
    return {
        "students": [
            { 
                "id": 1, 
                "name": "Akhil", 
                "course": "Python", 
                "city": "Hyderabad" 
            },
            { 
                "id": 2, 
                "name": "Sai", 
                "course": "FastAPI", 
                "city": "Vijayawada" 
            }
        ]
    }

@app.get("/college")
def college():
    return {
        "college_name": "Modal Institute of Engineering and Technology",
        "location": "Jammu",
        "department": "Computer Science-AIML",
        "current_module": "FastAPI Basics"
    }

@app.get("/technologies")
def technologies():
    return[
            "Python",
            "FastAPI",
            "JSON",
            "HTTP",
            "REST API"
        ]

@app.get("/students/{student_id}")
def get_student_by_id(student_id:int):
    return {
        "student_id":student_id ,
        "message": "Learning Dynamic URL's"
    }

@app.get("/course/{course_id}")
def courses(course_id):
    return{
        "courses": [
            { 
                "id": course_id, 
                "name": "Python Basics", 
                "duration": "1 week" 
            }
        ]
    }

@app.get("/books/{book_id}/author/{author_id}")
def get_book_author(book_id: int, author_id: int):
    return {
        "book_id": book_id,
        "author_id": author_id,
        "message": "Learning Dynamic URL's with multiple parameters"
    }

@app.get("/students/{student_id}/courses/{course_name}")
def get_student_course(student_id: int, course_name: str):
    return {
        "student_id": student_id,
        "course_name": course_name,
        "message": "Learning Dynamic URL's with multiple parameters"
    }