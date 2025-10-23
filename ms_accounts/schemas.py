# schemas.py
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List

# ---- CUSTOMER ----
class CustomerIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr

class CustomerOut(CustomerIn):
    id: int
    class Config:
        from_attributes = True

# ---- ACCOUNT ----
class AccountIn(BaseModel):
    number: str = Field(min_length=4, max_length=30)
    balance: float = 0.0
    owner_id: int  # id do cliente dono

class AccountOut(AccountIn):
    id: int
    class Config:
        from_attributes = True

# (Opcional) Customer detalhado já com contas
class CustomerWithAccounts(CustomerOut):
    accounts: List[AccountOut] = []
