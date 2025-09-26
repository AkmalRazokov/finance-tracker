from fastapi import APIRouter, Depends, status, HTTPException
from db.database import get_db
from models.models import Transaction, User, ModelName
from schemas.transactions_schema import TransactionCreate, TransactionSchema
from typing import List
from permissions import has_permission

transaction_route = APIRouter()

@transaction_route.post("/transaction", dependencies=[Depends(has_permission("add_transactions"))], response_model=TransactionCreate, status_code=status.HTTP_201_CREATED)
async def create_transaction(data:TransactionCreate, db = Depends(get_db)):
    transaction = Transaction(
        user_id = data.user_id,
        amount = data.amount,
        description = data.description,
        model_name = data.model_name
        )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction

@transaction_route.get("/transactions", dependencies=[Depends(has_permission("read_transactions"))], response_model=List[TransactionSchema], status_code=status.HTTP_200_OK)
async def get_transactions(db = Depends(get_db)):
    transactions = db.query(Transaction).all()
    return transactions

@transaction_route.get("/transactions/{user_id}", dependencies=[Depends(has_permission("read_transactions"))], response_model=List[TransactionSchema], status_code=status.HTTP_200_OK)
async def get_transactions_by_user_id(user_id:int, db = Depends(get_db)):
    transactions = db.query(Transaction).filter(Transaction.user_id == user_id).all()
    return transactions



@transaction_route.put("/transaction/{transaction_id}", dependencies=[Depends(has_permission("update_transaction"))], response_model=TransactionCreate, status_code=status.HTTP_200_OK)
async def update_transaction(transaction_id:int, data:TransactionCreate, db = Depends(get_db)):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    transaction.user_id = data.user_id
    transaction.amount = data.amount
    transaction.description = data.description
    transaction.model_name = data.model_name
    db.commit()
    db.refresh(transaction)
    return transaction


@transaction_route.delete("/transaction/{transaction_id}", dependencies=[Depends(has_permission("delete_transaction"))], status_code=status.HTTP_200_OK)
async def delete_transaction(transaction_id:int, db = Depends(get_db)):
    transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    db.delete(transaction)
    db.commit()
    return {"message":"transaction deleted"}






