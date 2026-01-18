from sqlalchemy import Column, Integer, String
# from pydantic import BaseModel
from database import Base
from database import engine


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255),unique=True,index=True)
    email = Column(String(255),unique=True,index=True)
    hash_password=Column(String(200))

Base.metadata.create_all(bind=engine)