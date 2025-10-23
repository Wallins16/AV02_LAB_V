from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db import Base, engine, get_db
from models import User
from schemas import RegisterIn, TokenOut, InvestmentIn, InvestmentOut
from repositories import UserRepo, InvestmentRepo
from auth import hash_pw, verify_pw, make_token, current_user
import requests

Base.metadata.create_all(bind=engine)
app = FastAPI(title="ms-investments", version="1.0.0")

# --- AUTENTICAÇÃO ---
@app.post("/auth/register", response_model=TokenOut, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterIn, db: Session = Depends(get_db)):
    repo = UserRepo(db)
    if repo.by_email(payload.email):
        raise HTTPException(status_code=400, detail="email em uso")
    u = repo.create(payload.email, hash_pw(payload.password))
    return {"access_token": make_token(u.id)}


@app.post("/auth/login", response_model=TokenOut)
def login(payload: RegisterIn, db: Session = Depends(get_db)):
    u = UserRepo(db).by_email(payload.email)
    if not u or not verify_pw(payload.password, u.password):
        raise HTTPException(status_code=401, detail="credenciais invalidas")
    return {"access_token": make_token(u.id)}


# --- INVESTIMENTOS ---
@app.post("/investments", response_model=InvestmentOut, status_code=status.HTTP_201_CREATED)
def create_inv(payload: InvestmentIn, u: User = Depends(current_user), db: Session = Depends(get_db)):
    inv = InvestmentRepo(db).create(u.id, payload.asset, payload.amount)

    # 🔗 Comunicação com o ms_accounts (solicitado pelo professor)
    try:
        requests.post(
            "http://127.0.0.1:8001/transactions",
            json={
                "user_id": u.id,
                "asset": payload.asset,
                "amount": payload.amount
            },
            timeout=5
        )
    except Exception as e:
        print(f"⚠️ Erro ao comunicar com ms-accounts: {e}")

    return inv


@app.get("/investments", response_model=list[InvestmentOut])
def list_inv(u: User = Depends(current_user), db: Session = Depends(get_db)):
    return InvestmentRepo(db).list(u.id)


@app.put("/investments/{id}", response_model=InvestmentOut)
def update_inv(id: int, payload: InvestmentIn, u: User = Depends(current_user), db: Session = Depends(get_db)):
    repo = InvestmentRepo(db)
    inst = repo.get(u.id, id)
    if not inst:
        raise HTTPException(status_code=404, detail="nao encontrado")
    return repo.update(inst, id, payload.model_dump())


@app.delete("/investments/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_inv(id: int, u: User = Depends(current_user), db: Session = Depends(get_db)):
    repo = InvestmentRepo(db)
    inst = repo.get(u.id, id)
    if not inst:
        raise HTTPException(status_code=404, detail="nao encontrado")
    repo.delete(inst)
    return
