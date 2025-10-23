# models.py
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)

    # relação 1:N -> um cliente tem várias contas
    accounts = relationship(
        "Account",
        back_populates="owner",
        cascade="all,delete-orphan"  # apaga contas ao apagar o cliente
    )

class Account(Base):
    __tablename__ = "accounts"
    id = Column(Integer, primary_key=True, index=True)
    number = Column(String(30), unique=True, nullable=False)
    balance = Column(Float, nullable=False, default=0.0)

    # chave estrangeira apontando para o cliente dono
    owner_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    owner = relationship("Customer", back_populates="accounts")
