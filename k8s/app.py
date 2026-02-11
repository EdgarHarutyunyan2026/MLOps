from fastapi import FastAPI
from pydantic import BaseModel
import mlflow
import mlflow.sklearn
import numpy as np
import os

# Устанавливаем URI для подключения к серверу MLflow
mlflow.set_tracking_uri("http://mlflow-service.default.svc.cluster.local:5000")

# Загрузка модели из MLflow
model_name = "HousePriceModel"
model = mlflow.sklearn.load_model(f"models:/{model_name}/2")  # версия модели 1

app = FastAPI()

# Модель данных для запроса
class InputData(BaseModel):
    area: float  # Площадь дома

@app.post("/predict")
def predict(input_data: InputData):
    # Преобразуем входные данные в формат, который ожидает модель
    X = np.array([[input_data.area]])
    # Применяем полиномиальное преобразование, если это нужно
    from sklearn.preprocessing import PolynomialFeatures
    poly = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly.fit_transform(X)

    # Получаем предсказание
    prediction = model.predict(X_poly)
    
    return {"predicted_price": prediction[0]}

