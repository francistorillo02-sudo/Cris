from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional

class Users(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    email: str
    password: str
    posts: List["Posts"] = Relationship(back_populates="author")

class Posts(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    content: str
    timestamp: str
    is_brainrot: bool = Field(default=False)
    user_id: int = Field(foreign_key="users.id")
    author: Users = Relationship(back_populates="posts")