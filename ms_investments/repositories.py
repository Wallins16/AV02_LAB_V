from sqlalchemy.orm import Session
from models import User,Investment
class UserRepo:
    def __init__(self,db:Session): self.db=db
    def by_email(self,email): return self.db.query(User).filter_by(email=email).first()
    def create(self,email,password): u=User(email=email,password=password); self.db.add(u); self.db.commit(); self.db.refresh(u); return u
class InvestmentRepo:
    def __init__(self,db:Session): self.db=db
    def create(self,owner_id,asset,amount): i=Investment(owner_id=owner_id,asset=asset,amount=amount); self.db.add(i); self.db.commit(); self.db.refresh(i); return i
    def list(self,owner_id): return self.db.query(Investment).filter_by(owner_id=owner_id).all()
    def get(self,owner_id,id): return self.db.query(Investment).filter_by(owner_id=owner_id,id=id).first()
    def update(self,inst,id,data): 
        for k,v in data.items(): setattr(inst,k,v)
        self.db.commit(); self.db.refresh(inst); return inst
    def delete(self,inst): self.db.delete(inst); self.db.commit()
