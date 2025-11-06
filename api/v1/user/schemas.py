from pydantic import BaseModel, EmailStr


class UserView(BaseModel):
    id: int
    username: str
    email: EmailStr
    

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    
class UserList(BaseModel):
    users: list[UserView]
