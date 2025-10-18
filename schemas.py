from pydantic import BaseModel
from typing import List, Optional

class User(BaseModel):
    id: int
    username: str
    email: str
    full_name: str

class PostCreate(BaseModel):
    text: str

class Like(BaseModel):
    user_id: int
    username: str

class Comment(BaseModel):
    user_id: int
    username: str
    text: str

class Post(BaseModel):
    id: int
    text: str
    owner_id: int
    likes: List[Like]
    comments: List[Comment]

class UserCreate(BaseModel):
    username: str
    email: str
    full_name: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str
