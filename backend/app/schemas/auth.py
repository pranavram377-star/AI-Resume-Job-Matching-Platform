from pydantic import BaseModel, EmailStr
class RegisterIn(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str = "candidate"
class LoginIn(BaseModel):
    email: EmailStr
    password: str
