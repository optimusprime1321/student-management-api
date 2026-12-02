from fastapi import APIRouter, HTTPException

from models import Student
from services import student_service

# prefix="/students" - bu router-dəki bütün URL-lər /students ilə başlayır.
# tags - Swagger UI-da endpoint-ləri qruplaşdırır.
router = APIRouter(prefix="/students", tags=["Students"])


@router.post("")
def create_student(student: Student) -> Student:
    return student_service.create_student(student)


@router.get("")
def get_students() -> list[Student]:
    return student_service.get_students()


@router.get("/{student_id}")
def get_student(student_id: int) -> Student:
    student = student_service.get_student(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.put("/{student_id}")
def update_student(student_id: int, updated_student: Student) -> Student:
    student = student_service.update_student(student_id, updated_student)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.delete("/{student_id}")
def delete_student(student_id: int):
    deleted = student_service.delete_student(student_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted"}
