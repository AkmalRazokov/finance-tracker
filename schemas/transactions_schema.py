from pydantic import BaseModel, field_validator
from models.models import ModelName 
from schemas.user_schema import UserSchema

class TransactionSchema(BaseModel):
    id: int
    amount: float
    description: str
    user: UserSchema
    model_name: ModelName

    class Config:
        from_attributes = True


class TransactionCreate(BaseModel):
    user_id : int
    amount: float
    description: str
    model_name: ModelName

    class Config:
        from_attributes = True