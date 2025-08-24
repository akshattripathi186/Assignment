from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
import logging
# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# Instrumentation for Prometheus
Instrumentator().instrument(app).expose(app)

@app.get("/hello")
async def hello():
    logger.info("Hello endpoint was called")
    return {"message": "Hello, FastAPI with Monitoring!"}
