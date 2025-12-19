FROM python:3.11-slim

WORKDIR /app

# Copy shared code first
COPY shared /app/shared

# Copy requirements and install dependencies
COPY api-gateway/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY api-gateway/ .

EXPOSE 8080

CMD ["python", "gateway.py"]

