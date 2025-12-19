# Python CI App - Microservices Architecture

A sample microservices application demonstrating a basic Python-based architecture with multiple services, API gateway, and Docker containerization.

## Project Structure

```
python-ci-app/
├── monolith/          # Monolithic service
├── auth-service/      # Authentication service
├── payment-service/   # Payment processing service
├── api-gateway/       # API Gateway for routing
├── shared/            # Shared utilities and common code
└── docker-compose.yml # Docker orchestration
```

## Services

### 1. Monolith Service (Port 5000)
- Simple monolithic application
- Endpoints:
  - `GET /health` - Health check
  - `GET /api/data` - Get data
  - `POST /api/data` - Create data

### 2. Auth Service (Port 5001)
- User authentication and authorization
- Endpoints:
  - `GET /health` - Health check
  - `POST /api/auth/login` - User login
  - `POST /api/auth/register` - User registration
  - `POST /api/auth/validate` - Validate token

### 3. Payment Service (Port 5002)
- Payment processing
- Endpoints:
  - `GET /health` - Health check
  - `POST /api/payments` - Create payment
  - `GET /api/payments/<id>` - Get payment by ID
  - `GET /api/payments` - List payments

### 4. API Gateway (Port 8080)
- Routes requests to appropriate microservices
- Endpoints:
  - `GET /health` - Health check
  - `/api/auth/*` - Routes to auth service
  - `/api/payments/*` - Routes to payment service
  - `/api/data/*` - Routes to monolith service

## Getting Started

### Prerequisites
- Docker and Docker Compose installed
- Python 3.11+ (for local development)

### Running with Docker Compose

1. **Production mode:**
   ```bash
   docker-compose up --build
   ```

2. **Development mode (with hot reload):**
   ```bash
   docker-compose -f docker-compose.dev.yml up --build
   ```

### Running Locally (without Docker)

1. Install dependencies for each service:
   ```bash
   cd monolith && pip install -r requirements.txt
   cd ../auth-service && pip install -r requirements.txt
   cd ../payment-service && pip install -r requirements.txt
   cd ../api-gateway && pip install -r requirements.txt
   ```

2. Run each service in separate terminals:
   ```bash
   # Terminal 1
   cd monolith && python main.py
   
   # Terminal 2
   cd auth-service && python app.py
   
   # Terminal 3
   cd payment-service && python app.py
   
   # Terminal 4
   cd api-gateway && python gateway.py
   ```

## API Examples

### Authentication

**Register a user:**
```bash
curl -X POST http://localhost:8080/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "test123"}'
```

**Login:**
```bash
curl -X POST http://localhost:8080/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### Payments

**Create a payment:**
```bash
curl -X POST http://localhost:8080/api/payments \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100.50,
    "currency": "USD",
    "user_id": "user123",
    "description": "Test payment"
  }'
```

**Get payment:**
```bash
curl http://localhost:8080/api/payments/PAY-000001
```

### Monolith

**Get data:**
```bash
curl http://localhost:8080/api/data
```

**Create data:**
```bash
curl -X POST http://localhost:8080/api/data \
  -H "Content-Type: application/json" \
  -d '{"id": "123", "name": "test"}'
```

## Health Checks

All services provide health check endpoints:
```bash
curl http://localhost:5000/health  # Monolith
curl http://localhost:5001/health  # Auth Service
curl http://localhost:5002/health  # Payment Service
curl http://localhost:8080/health  # API Gateway
```

## Development

- Services use Flask framework
- Shared utilities are in the `shared/` directory
- Each service has its own Dockerfile
- Development mode includes volume mounts for hot reload

## Notes

- This is a sample/demo project for learning purposes
- In-memory storage is used (data is lost on restart)
- Authentication tokens are simplified (use JWT in production)
- No database integration (add as needed)
- No authentication middleware in gateway (add as needed)

## License

This is a sample project for educational purposes.

