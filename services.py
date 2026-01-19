
from sqlalchemy.orm import Session
from models import User, Course


def create_user(db: Session, email: str, password: str, role: str):
    user = User(email=email, password=password, role=role)
    db.add(user)
    db.commit()
    return user

def authenticate_user(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

 
def get_all_courses(db: Session):
    return db.query(Course).all()

def add_course(db: Session, title: str, instructor_id: int):
    course = Course(title=title, instructor_id=instructor_id)
    db.add(course)
    db.commit()
    return course

def delete_course(db: Session, course_id: int):
    course = db.query(Course).get(course_id)
    if course:
        db.delete(course)
        db.commit()
    return course
