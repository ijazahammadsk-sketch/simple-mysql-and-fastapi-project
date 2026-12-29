from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, Base, SessionLocal
from models import Student

app = FastAPI()

Base.metadata.create_all(bind=engine)


# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Insert student data
@app.post("/students")
def create_student(name: str, age: int, email: str,
                   db: Session = Depends(get_db)):

    student = Student(
        name=name,
        age=age,
        email=email
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


# Display student data
@app.get("/students")
def get_students(db: Session = Depends(get_db)):

    students = db.query(Student).all()

    return students