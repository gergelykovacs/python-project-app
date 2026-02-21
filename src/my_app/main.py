from fastapi import Depends, FastAPI, HTTPException, Request

from .config import ProjectProperties
from .model import Data
from .service import Calculator

app = FastAPI()


# Dependency Providers
def get_calculator():
    return Calculator()


def get_project_properties():
    return ProjectProperties()


# Routes, Controllers
@app.get("/add")
def add_numbers(a: int, b: int, calc: Calculator = Depends(get_calculator)):
    return {"result": calc.add(a, b)}


@app.get("/divide")
def divide_numbers(a: int, b: int, calc: Calculator = Depends(get_calculator)):
    try:
        return {"result": calc.divide(a, b)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/echo/{id}")
async def echo(id: int, data: Data, request: Request, properties: ProjectProperties = Depends(get_project_properties)):
    return {
        "request": {
            "method": request.method,
            "url": str(request.url),
            "headers": dict(request.headers),
            "query_params": dict(request.query_params),
            "path_params": request.path_params,
            "body": (await request.body()).decode("utf-8"),
        },
        "id": id,
        "data": data,
        "name": properties.name(),
    }


@app.get("/health/live")
def health_live():
    """Liveness probe: Is the application running?"""
    return {"status": "alive"}


@app.get("/health/ready")
def health_ready():
    """Readiness probe: Is the application ready to accept traffic?"""
    # TODO: Add checks for database, cache, or external service connectivity here.
    # If not ready, raise HTTPException(status_code=503, detail="Service Unavailable")
    return {"status": "ready"}
