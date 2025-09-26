from fastapi import APIRouter, Depends, status
from db.database import get_db
from models.models import Transaction, ModelName
from schemas.transactions_schema import TransactionSchema
from permissions import has_permission

sum_route = APIRouter()


@sum_route.post("/sum", dependencies=[Depends(has_permission("read_transactions"))], response_model=float, status_code=status.HTTP_200_OK)
def get_sum(id:int, model_name:ModelName, db = Depends(get_db)):
    transactions = db.query(Transaction).filter(Transaction.user_id == id).filter(Transaction.model_name == model_name).all()
    total = 0
    for transaction in transactions:
        total+= transaction.amount
    return total