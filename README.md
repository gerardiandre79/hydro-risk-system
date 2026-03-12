Hydro Risk Monitoring System

Architecture

FastAPI REST API
ML inference service
ETL ingestion pipeline
PostGIS database
MinIO object storage
React dashboard

Development

Requirements

Docker
Docker Compose

Run

docker compose up --build

Access

API
http://localhost:8000

Dashboard
http://localhost:3000

Production Deployment

Build ARM images

docker buildx build --platform linux/arm64 .

Transfer images to Jetson Nano.

Run

docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d

Monitoring

docker logs container_name

Backup

Postgres

docker exec hydro-db pg_dump hydro > backup.sql

Scaling

ETL and ML containers can be scaled:

docker compose up --scale ml=2

Su Mac:

docker buildx build --platform linux/arm64 -t hydro-api ./api

Su Jetson:

docker compose up -d