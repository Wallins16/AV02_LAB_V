# main.py
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db import get_db, init_db
from repositories import CustomerRepo, AccountRepo
from schemas import CustomerIn, CustomerOut, CustomerWithAccounts, AccountIn, AccountOut

app = FastAPI(title="ms-accounts", version="1.0.0")
init_db()

# ----- HEALTH -----
@app.get("/health")
def health():
    return {"status": "ok"}

# ----- CUSTOMERS -----
@app.post("/customers", response_model=CustomerOut, status_code=status.HTTP_201_CREATED)
def create_customer(payload: CustomerIn, db: Session = Depends(get_db)):
    repo = CustomerRepo(db)
    if repo.by_email(payload.email):
        raise HTTPException(status_code=400, detail="email já cadastrado")
    return repo.create(payload)

@app.get("/customers", response_model=list[CustomerOut])
def list_customers(db: Session = Depends(get_db)):
    return CustomerRepo(db).list()

@app.get("/customers/{id}", response_model=CustomerOut)
def get_customer(id: int, db: Session = Depends(get_db)):
    obj = CustomerRepo(db).get(id)
    if not obj:
        raise HTTPException(status_code=404, detail="não encontrado")
    return obj

# (Opcional) Customer com contas (mostra a relação)
@app.get("/customers/{id}/with-accounts", response_model=CustomerWithAccounts)
def get_customer_with_accounts(id: int, db: Session = Depends(get_db)):
    obj = CustomerRepo(db).get(id)
    if not obj:
        raise HTTPException(status_code=404, detail="não encontrado")
    return obj  # Pydantic lê .accounts por from_attributes=True

# ----- ACCOUNTS -----
@app.post("/accounts", response_model=AccountOut, status_code=status.HTTP_201_CREATED)
def create_account(payload: AccountIn, db: Session = Depends(get_db)):
    # valida dono existente
    if not CustomerRepo(db).get(payload.owner_id):
        raise HTTPException(status_code=400, detail="owner_id inválido")
    # valida number único
    repo = AccountRepo(db)
    if repo.by_number(payload.number):
        raise HTTPException(status_code=400, detail="número de conta já existe")
    return repo.create(payload)

@app.get("/accounts", response_model=list[AccountOut])
def list_accounts(db: Session = Depends(get_db)):
    return AccountRepo(db).list()

@app.get("/customers/{owner_id}/accounts", response_model=list[AccountOut])
def list_accounts_by_customer(owner_id: int, db: Session = Depends(get_db)):
    if not CustomerRepo(db).get(owner_id):
        raise HTTPException(status_code=404, detail="cliente não encontrado")
    return AccountRepo(db).list_by_owner(owner_id)
