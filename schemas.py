from pydantic import BaseModel

class UserBase(BaseModel):
    username : str
    email : str
    
class UserCreate(UserBase):
    hash_password: str

class User(UserBase):
    id: int
    class Config:
        orm_mode = True # Use from_attributes=True for Pydantic v2
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        orm_mode = True
        from_attributes = True