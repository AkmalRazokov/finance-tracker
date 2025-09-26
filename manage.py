from fastapi import FastAPI
from db.database import BaseModel
from views.user_views import user_route
from views.transaction_views import transaction_route
from views.sum_income_expense import sum_route
from views.search_transactions import search_route
import uvicorn

app = FastAPI()
app.include_router(user_route, prefix="/auth", tags=["Authentication endpoints"])
app.include_router(transaction_route, prefix="/auth", tags=["Transactions endpoints"])
app.include_router(search_route, prefix="/auth", tags=["Search endpoints"])
app.include_router(sum_route, prefix="/auth", tags=["Sum endpoints"])

if __name__ == "__main__":
    uvicorn.run("manage:app", host="localhost", port=8000, reload=True)

    