# Базовый образ
FROM python:3.9-slim

# Устанавливаем зависимости
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir mlflow psycopg2-binary
RUN pip install --no-cache-dir  boto3

# Устанавливаем переменные окружения для MLflow и MinIO (если необходимо)
ENV MLFLOW_TRACKING_URI="http://mlflow-service:5000"
ENV MINIO_URL="http://minio-service:9000"
ENV MLFLOW_S3_ENDPOINT_URL="http://minio-service:9000"

# Открываем порт для FastAPI
EXPOSE 8080

# Запускаем приложение
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]

