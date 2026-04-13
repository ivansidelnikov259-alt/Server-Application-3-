from pydantic import BaseModel

# Модели для задания 6.2
class UserBase(BaseModel):
    username: str

class User(UserBase):
    password: str

class UserInDB(UserBase):
    hashed_password: str

# Модель для задания 8.1
class UserRegister(BaseModel):
    username: str
    password: str

# Модели для задания 8.2 (Todo)
class TodoCreate(BaseModel):
    title: str
    description: str

class TodoUpdate(BaseModel):
    title: str
    description: str
    completed: bool

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool