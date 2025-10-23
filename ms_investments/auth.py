from datetime import datetime,timedelta
import jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from config import settings
from db import get_db
from models import User
pwd=CryptContext(schemes=["bcrypt"],deprecated="auto")
security=HTTPBearer()
def hash_pw(p): return pwd.hash(p)
def verify_pw(p,h): return pwd.verify(p,h)
def make_token(sub:int):
    exp=datetime.utcnow()+timedelta(minutes=settings.ACCESS_MIN)
    return jwt.encode({"sub":sub,"exp":exp},settings.JWT_SECRET,algorithm=settings.JWT_ALG)
def current_user(creds:HTTPAuthorizationCredentials=Depends(security),db:Session=Depends(get_db)):
    try:
        payload=jwt.decode(creds.credentials,settings.JWT_SECRET,algorithms=[settings.JWT_ALG])
        u=db.get(User,int(payload["sub"]))
        if not u: raise Exception()
        return u
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="invalid token")
