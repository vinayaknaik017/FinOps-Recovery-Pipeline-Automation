# Use a lightweight Python base image
FROM python:3.10-slim

WORKDIR /app

COPY app/requirements.txt .

RUN pip install --no-cache-dir -r app/requirements.txt

COPY app/ .

ENV PORT=5000
ENV MODEL_PATH=/app/model/dummy_model.pkl

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app", "--workers", "2", "--timeout", "30"]
