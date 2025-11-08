FROM python:3.10-slim
WORKDIR /app
COPY api/requirements.txt .
RUN pip install -r api/requirements.txt
COPY . /app
ENV MODEL_PATH=/app/models/dummy_model.joblib
EXPOSE 5000
CMD ["python", "api/app.py"]
