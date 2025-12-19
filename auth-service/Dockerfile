FROM python:3.11-slim

WORKDIR /app

# Copy shared code first
COPY shared /app/shared

# Copy requirements and install dependencies
COPY auth-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY auth-service/ .

EXPOSE 5001

CMD ["python", "app.py"]

