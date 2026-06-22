from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from catboost import CatBoostClassifier
import os

from app.schemas import CustomerIn, PredictOut
from app.pipeline import prepare_features

models_registry = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    model_path = os.path.join("model", "catboost_model.cbm")
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Файл модели не найден по пути {model_path}. Сначала сохрани его!")

    model = CatBoostClassifier()
    model.load_model(model_path)
    models_registry["catboost"] = model
    print("Модель CatBoost успешно загружена в память")

    yield
    models_registry.clear()

app = FastAPI(
    title="Telecom Churn Prediction API",
    description="Сервис для предсказания оттока клиентов на базе CatBoost",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/")
def read_root():
    return {"message": "Telecom Churn API исправно работает. Перейдите на /docs для тестирования."}

@app.post("/predict", response_model=PredictOut)
async def predict_churn(customer: CustomerIn):
    try:
        model = models_registry.get("catboost")
        if not model:
            raise HTTPException(status_code=500, detail="Модель не инициализирована.")

        raw_data = customer.model_dump()
        processed_df = prepare_features(raw_data)

        proba_churn = float(model.predict_proba(processed_df)[0][1])

        OPTIMAL_THRESHOLD = 0.383
        prediction = 1 if proba_churn >= OPTIMAL_THRESHOLD else 0

        if proba_churn < 0.3:
            risk_level = "Low"
        elif proba_churn < 0.6:
            risk_level = "Medium"
        else:
            risk_level = "High"

        return PredictOut(
            churn_probability=round(proba_churn, 4),
            prediction=prediction,
            risk_level=risk_level
        )

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Ошибка при обработке запроса: {str(e)}")