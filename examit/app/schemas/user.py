from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: int | None = None

# данные, возвращаемые в ответе
class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: int | None = None

    class Config:
        from_attributes = True   # чтобы превратить ORM-объект в схему

class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    age: int | None = None