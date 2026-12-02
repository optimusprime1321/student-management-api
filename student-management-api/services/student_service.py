from sqlmodel import Session, select

from database import engine
from models import Student

# Service - verilənlər bazası ilə işləyən funksiyalar burada yazılır.
# HTTP (status kodu, HTTPException) haqqında heç nə bilmir.


def create_student(student: Student) -> Student:
    # Session - baza ilə işləmək üçün açılan "iş sessiyası"dır.
    with Session(engine) as session:
        session.add(student)
        # commit() dəyişiklikləri bazaya yazır.
        session.commit()
        # refresh() bazanın yaratdığı id-ni obyektə geri yükləyir.
        session.refresh(student)
        return student


def get_students() -> list[Student]:
    with Session(engine) as session:
        # select(Student) -> SELECT * FROM student
        return session.exec(select(Student)).all()


def get_student(student_id: int) -> Student | None:
    with Session(engine) as session:
        # session.get() primary key ilə bir sətir tapır. Tapmasa None qaytarır.
        return session.get(Student, student_id)


def update_student(student_id: int, updated_student: Student) -> Student | None:
    with Session(engine) as session:
        student = session.get(Student, student_id)
        if not student:
            return None

        student.first_name = updated_student.first_name
        student.last_name = updated_student.last_name
        student.age = updated_student.age
        student.email = updated_student.email

        session.add(student)
        session.commit()
        session.refresh(student)
        return student


def delete_student(student_id: int) -> bool:
    with Session(engine) as session:
        student = session.get(Student, student_id)
        if not student:
            return False

        session.delete(student)
        session.commit()
        return True
