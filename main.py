
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import User
from schemas import (UserRegister, UserLogin, TokenResponse,CourseCreate, CourseOut)
from auth import (
    hash_password, verify_password,
    create_token, get_current_user,
    ACCESS_TOKEN_EXPIRE_MINUTES
)
import services

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
     allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

#  REGISTER 
@app.post("/register")
def register(data: UserRegister, db: Session = Depends(get_db)):
    services.create_user(
        db,
        data.email,
        hash_password(data.password),
        data.role
    )
    return {"message": "Registered successfully"}

# LOGIN 
@app.post("/login", response_model=TokenResponse)
def login(data: UserLogin, db: Session = Depends(get_db)):
    user = services.authenticate_user(db, data.email)

    if not user or not verify_password(data.password, user.password):
        raise HTTPException(401, "Invalid credentials")

    token = create_token({"id": user.id, "role": user.role})

    return {
        "access_token": token,
        "token_type": "bearer",
        "role": user.role,
        "expires_in_minutes": ACCESS_TOKEN_EXPIRE_MINUTES
    }

#  VIEW COURSES 
@app.get("/courses", response_model=list[CourseOut])
def view_courses(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return services.get_all_courses(db)

# ADD COURSE
@app.post("/courses")
def add_course(
    data: CourseCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if user.role != "instructor":
        raise HTTPException(403, "Only instructor can add courses")

    services.add_course(db, data.title, user.id)
    return {"message": "Course added"}

# DELETE COURSE 
@app.delete("/courses/{course_id}")
def delete_course(
    course_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if user.role != "instructor":
        raise HTTPException(403, "Not allowed")

    services.delete_course(db, course_id)
    return {"message": "Course deleted"}
