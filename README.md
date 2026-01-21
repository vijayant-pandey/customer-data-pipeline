# Customer Data Pipeline

## Services
- Flask Mock Server (Port 5000)
- FastAPI Pipeline Service (Port 8000)
- PostgreSQL Database

## Setup

### Prerequisites
- Docker
- Docker Compose

### Start Services
```bash
docker-compose up -d --build



## Notes
- All services are containerized using Docker Compose
- Database credentials are passed via environment variables
- Ingestion handles pagination and upserts automatically
