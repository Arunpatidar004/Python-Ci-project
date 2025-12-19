FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install dependencies
COPY monolith/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY monolith/ .

EXPOSE 5000

CMD ["python", "main.py"]

