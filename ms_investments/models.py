from sqlalchemy import Column,Integer,String,Numeric,ForeignKey
from sqlalchemy.orm import relationship
from db import Base
class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    email=Column(String(120),unique=True,nullable=False,index=True)
    password=Column(String(200),nullable=False)
    investments=relationship("Investment",back_populates="owner",cascade="all,delete-orphan")
class Investment(Base):
    __tablename__="investments"
    id=Column(Integer,primary_key=True,index=True)
    asset=Column(String(50),nullable=False)
    amount=Column(Numeric(12,2),nullable=False)
    owner_id=Column(Integer,ForeignKey("users.id"),nullable=False,index=True)
    owner=relationship("User",back_populates="investments")
