from fastapi import Depends, FastAPI, HTTPException

from my_app.calculator import Calculator

app = FastAPI()


# Dependency Provider (Like a @Bean)
def get_calculator():
    return Calculator()


# Inject it into the route
@app.get("/add")
def add_numbers(a: int, b: int, calc: Calculator = Depends(get_calculator)):
    return {"result": calc.add(a, b)}


@app.get("/divide")
def divide_numbers(a: int, b: int, calc: Calculator = Depends(get_calculator)):
    try:
        return {"result": calc.divide(a, b)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# Health check (standard for container orchestrators)
@app.get("/health")
def health_check():
    return {"status": "ok"}
