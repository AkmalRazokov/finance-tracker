from fastapi import APIRouter, Depends, status
from db.database import get_db
from models.models import Transaction, ModelName
from schemas.transactions_schema import TransactionSchema
from typing import List
from permissions import has_permission

search_route = APIRouter()

@search_route.get("/search", dependencies=[Depends(has_permission("read_transactions"))], response_model=List[TransactionSchema], status_code=status.HTTP_200_OK)
async def search_transactions(user_id:int, model_name:ModelName, db = Depends(get_db)):
    transactions = db.query(Transaction).filter(Transaction.user_id==user_id).filter(Transaction.model_name == model_name).all()
    return transactions


@search_route.get("/search/{user_id}", dependencies=[Depends(has_permission("read_transactions"))], response_model=List[TransactionSchema], status_code=status.HTTP_200_OK)
async def search_transactions_by_user_id(user_id:int, amount:float, db = Depends(get_db)):
    transactions = db.query(Transaction).filter(Transaction.user_id == user_id).filter(Transaction.amount == amount).all()
    return transactions
