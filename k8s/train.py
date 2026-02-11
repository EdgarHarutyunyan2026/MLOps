from dotenv import load_dotenv
import os
import numpy as np
import mlflow
import mlflow.sklearn
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error

# 0. Загружаем конфиг
load_dotenv()
mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI"))
os.environ["MLFLOW_S3_ENDPOINT_URL"] = os.getenv("MLFLOW_S3_ENDPOINT_URL")
os.environ["AWS_ACCESS_KEY_ID"] = os.getenv("AWS_ACCESS_KEY_ID")
os.environ["AWS_SECRET_ACCESS_KEY"] = os.getenv("AWS_SECRET_ACCESS_KEY")
os.environ["AWS_DEFAULT_REGION"] = os.getenv("AWS_DEFAULT_REGION")

# 1. Данные
X = np.array([[40], [60], [90], [200], [400], [500], [600]])
y = np.array([100, 150, 200, 300, 400, 500, 600])

# 2. Эксперимент
mlflow.set_experiment("house_price_experiment-2")

with mlflow.start_run() as run:

    # 3. Полиномиальные признаки
    poly = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly.fit_transform(X)
    
    model = LinearRegression()
    model.fit(X_poly, y)

    # 4. Предсказания и ошибка
    predictions = model.predict(X_poly)
    mse = mean_squared_error(y, predictions)

    # 5. Логируем параметры
    mlflow.log_param("degree", 2)
    mlflow.log_metric("mse", mse)

    # 6. Логируем модель
    mlflow.sklearn.log_model(
        sk_model=model,
        artifact_path="model",
        registered_model_name="HousePriceModel"
    )

    run_id = run.info.run_id
    print(f"Run успешно залогирован в MLflow. Run ID: {run_id}")
    print(f"v2 модели создана, MSE = {mse}")

