from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CourseCreate(BaseModel):
    id: int
    code: str
    name: str
    duration: int
    fee: float

class CourseUpdate(BaseModel):
    code: str
    name: str
    duration: int = Field(gt = 0)
    fee: float = Field(gt = 0)

@app.post('/courses')
def create_product(new_course: CourseCreate):
    courses.append({
        "id": new_course.id, 
        "code": new_course.code, 
        "name": new_course.name, 
        "duration": new_course.duration, 
        "fee": new_course.fee
    })

    return {
        "message": "Them khoa hoc moi thanh cong",
        "data": new_course
    }

@app.get('/courses')
def get_all_courses():
    return {
        "data": courses
    }

@app.get('/courses/{course_id}')
def get_course_by_id(course_id: int):
    return {
        "data": next((c for c in courses if c['id'] == course_id), None)
    }

@app.put('/courses/{course_id}')
def update_course(course_id: int, update_course: CourseUpdate):
    for course in courses:
        if course['id'] == course_id:
            course['code'] == update_course.code
            course['name'] == update_course.name
            course['duration'] == update_course.duration
            course['fee'] == update_course.fee
            return {
                "message": "Cap nhat san pham thanh cong",
                "data": {
                    'id': course_id,
                    'code': update_course.code,
                    'name': update_course.name,
                    'duration': update_course.duration,
                    'fee': update_course.fee
                }
            }
        
    return {
        "message": "Khong tim thay khoa hoc",
        "data": None
    }

@app.delete('/courses/{course_id}')
def delete_course(course_id: int):
    for course in courses:
        if course['id'] == course_id:
            courses.remove(course)
            return {
                "message": "Xoa san pham thanh cong",
                "data": course
            }
        
    return {
        "message": "Khong tim thay san pham",
        "data": None
    }