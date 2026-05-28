from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
import models
import schemas
from datetime import datetime
from typing import Optional

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"message":"Personal Finance Tracker API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/transactions", response_model=schemas.TransactionResponse, status_code=201)
def create_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(get_db)):
    db_transaction = models.Transaction(
        name=transaction.name,
        amount=transaction.amount,
        datetime=datetime.now(),
        category=transaction.category,
        payment_medium=transaction.payment_medium,
        payment_source=transaction.payment_source,
        notes=transaction.notes
    )
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

@app.get("/transactions", response_model=list[schemas.TransactionResponse])
def get_transactions(
    category: Optional[str] = None,
    payment_medium: Optional[str] = None,
    db: Session = Depends(get_db)):

    query = db.query(models.Transaction)

    if category:
        query = query.filter(models.Transaction.category == category)
    if payment_medium:
        query = query.filter(models.Transaction.payment_medium == payment_medium)

    return query.all()

@app.put("/transactions/{transaction_id}", response_model=schemas.TransactionResponse)
def update_transaction(transaction_id: int, transaction: schemas.TransactionCreate, db: Session = Depends(get_db)):
    db_transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    
    db_transaction.name = transaction.name
    db_transaction.amount = transaction.amount
    db_transaction.category = transaction.category
    db_transaction.payment_medium = transaction.payment_medium
    db_transaction.payment_source = transaction.payment_source
    db_transaction.notes = transaction.notes
    
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

@app.delete("/transactions/{transaction_id}", status_code=204)
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    db_transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    
    db.delete(db_transaction)
    db.commit()
    return None
