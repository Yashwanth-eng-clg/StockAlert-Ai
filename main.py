
from datetime import datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import create_database
from routes.medicines import router as medicines_router
from prediction import predict_medicine_demand

APP_NAME = "StockAlert AI"
APP_VERSION = "1.0.0"

app = FastAPI(
    title=APP_NAME,
    description="Smart Pharmacy Inventory Management System",
    version=APP_VERSION
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:5174",
    "http://127.0.0.1:5174"
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.on_event("startup")
def startup_event():
    create_database()


app.include_router(medicines_router)


@app.get("/")
def home():
    return {
        "success": True,
        "application": APP_NAME,
        "version": APP_VERSION,
        "message": "Welcome to StockAlert AI",
        "status": "Backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "success": True,
        "status": "Healthy",
        "checked_at": datetime.now().isoformat()
    }


@app.get("/api/info")
def application_info():
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "modules": [
            "Dashboard",
            "Medicine Management",
            "Inventory Management",
            "AI Demand Prediction",
            "Stock Alerts",
            "Reports"
        ]
    }

@app.get("/api/predictions/")
def get_medicine_predictions():
    predictions = predict_medicine_demand()

    return {
        "success": True,
        "message": "Medicine demand prediction completed",
        "total_medicines": len(predictions),
        "predictions": predictions
    }
@app.get("/api/predictions/")
def get_medicine_predictions():
    predictions = predict_medicine_demand()

    return {
        "success": True,
        "message": "Medicine demand prediction completed",
        "total_medicines": len(predictions),
        "predictions": predictions
    }