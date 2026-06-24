from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    username: str
    email : str

class UserCreate(UserBase):
    password : str

class UserOut(UserBase):
    id :int
    is_active: bool
    role: str

    class Config:
        from_attributes = True

class TaskBase(BaseModel):
    title: str
    description: str
    priority : str = "medium"
    due_date : Optional[datetime] = None


class TaskCreate(TaskBase):
    pass

class TaskOut(TaskBase):
    id : int
    status : bool
    user_id: int

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token : str
    token_type : str


