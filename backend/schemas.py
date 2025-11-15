from pydantic import BaseModel, EmailStr

class SuperAdminCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class SuperAdminLogin(BaseModel):
    email: EmailStr
    password: str

class SuperAdminOut(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        orm_mode = True
