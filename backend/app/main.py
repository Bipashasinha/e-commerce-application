from fastapi import FastAPI

app = FastAPI(
    title="ShopSphere API",
    description="Backend API for ShopSphere Ecommerce",
    version="1.0.0"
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