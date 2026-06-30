from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]


@app.post('/registrations')
def add_registration(stu_id: int, course_id: int):
    if stu_id not in [stu.get('id') for stu in students] or course_id not in [course.get('id') for course in courses]:
        return {
            'message': 'ID not found'
        }
        
    for regis in registrations:
        if stu_id == regis.get('student_id') and course_id == regis.get('course_id'):
            return {
                    "detail": "Student already registered this course"
                    }
            
    total_stu_in_course = [c.get('capacity') for c in courses if c.get('id') == course_id][0]
    
    total_stu_in_regis = len([r for r in registrations if r.get('course_id') == course_id])
    
    if total_stu_in_course <= total_stu_in_regis:
        return {
                "detail": "Course is full"
                }
        
    registrations.append({
        'id': max([r.get('id') for r in registrations ], default=0) + 1,
        'student_id': stu_id,
        'course_id': course_id
        
    })
    return {
        'message': 'Successfull',
        'data': registrations
    }