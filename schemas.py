from pydantic import BaseModel

class UserRegister(BaseModel):
    email: str
    password: str
    role: str

class UserLogin(BaseModel):
    email: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    role: str
    expires_in_minutes: int


class CourseCreate(BaseModel):
    title: str

class CourseOut(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True