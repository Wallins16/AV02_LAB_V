from pydantic import BaseModel, EmailStr, constr, condecimal
class RegisterIn(BaseModel):
    email: EmailStr
    password: constr(min_length=6,max_length=64)
class TokenOut(BaseModel):
    access_token:str; token_type:str="bearer"
class InvestmentIn(BaseModel):
    asset: constr(min_length=2,max_length=50)
    amount: condecimal(max_digits=12,decimal_places=2)
class InvestmentOut(BaseModel):
    id:int; asset:str; amount:condecimal(max_digits=12,decimal_places=2)
    class Config: from_attributes=True
