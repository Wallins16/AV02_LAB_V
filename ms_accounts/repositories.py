# repositories.py
from sqlalchemy.orm import Session
from sqlalchemy import select
from models import Customer, Account
from schemas import CustomerIn, AccountIn
from typing import List


class CustomerRepo:
    def __init__(self, db: Session):
        self.db = db

    def by_email(self, email: str) -> Customer | None:
        return self.db.execute(select(Customer).where(Customer.email == email)).scalar_one_or_none()

    def create(self, data: CustomerIn) -> Customer:
        obj = Customer(name=data.name, email=data.email)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def list(self) -> List[Customer]:
        return self.db.execute(select(Customer)).scalars().all()

    def get(self, id_: int) -> Customer | None:
        return self.db.get(Customer, id_)

    def delete(self, obj: Customer) -> None:
        self.db.delete(obj)
        self.db.commit()


class AccountRepo:
    def __init__(self, db: Session):
        self.db = db

    def by_number(self, number: str) -> Account | None:
        return self.db.execute(select(Account).where(Account.number == number)).scalar_one_or_none()

    def create(self, data: AccountIn) -> Account:
        obj = Account(number=data.number, balance=data.balance, owner_id=data.owner_id)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def list(self) -> List[Account]:
        return self.db.execute(select(Account)).scalars().all()

    def list_by_owner(self, owner_id: int) -> List[Account]:
        return self.db.execute(select(Account).where(Account.owner_id == owner_id)).scalars().all()

    def get(self, id_: int) -> Account | None:
        return self.db.get(Account, id_)

    def delete(self, obj: Account) -> None:
        self.db.delete(obj)
        self.db.commit()
