Create the FastAPI Service

Install FastAPI + Uvicorn:
pip install fastapi uvicorn prometheus-fastapi-instrumentator opentelemetry-sdk opentelemetry-instrumentation-fastapi opentelemetry-exporter-otlp

Run the service:

uvicorn main:app --reload --host 0.0.0.0 --port 8000

start the docker 
docker-compose up -d

