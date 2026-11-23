from fastapi import FastAPI
from app.routers import documents
app = FastAPI(
    title = "Expiry Watch",
    description = "Document expiry tracking system",
    version = "1.0.0"
)
app.include_router(documents.router)
@app.get("/")
def home():
    return {

        "message":"Welcome to ExpiryWatch",
        "status":"Application running successfully"
    }