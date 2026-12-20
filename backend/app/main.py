
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from fastapi import FastAPI

from app.db.database import SessionLocal
from app.api.routes.products import router as product_router


app = FastAPI(
    title="ShopSphere API",
    description="Backend API for ShopSphere Ecommerce",
    version="1.0.0"
)


# Register Product API routes
app.include_router(
    product_router,
    prefix="/api/v1/products",
    tags=["Products"]
)


@app.get("/")
def home():
    return {
        "message": "Welcome to ShopSphere API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/health/db")
def database_health():

    db = SessionLocal()

    try:
        db.execute(text("SELECT 1"))

        return {
            "database": "connected",
            "status": "healthy"
        }

    except SQLAlchemyError as error:
        return {
            "database": "disconnected",
            "error": str(error)
        }

    finally:
        db.close()
