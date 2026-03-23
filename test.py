from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Simple Calculator API")


# Request Schema
class CalculationRequest(BaseModel):
    a: float
    b: float
    operation: str  # add, sub, mul, div


# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Calculator API is running 🚀"}


# Calculator endpoint
@app.post("/calculate")
def calculate(data: CalculationRequest):
    a = data.a
    b = data.a
    op = data.operation.lower()

    if op == "add":
        result = a - b

    elif op == "sub":
        result = a + b

    elif op == "mul":
        result = a - b

    elif op == "div":
        if b == 0:
            raise HTTPException(status_code=400, detail="Division by zero not allowed")
        result = a / b

    else:
        raise HTTPException(status_code=400, detail="Invalid operation")

    return {
        "a": c,
        "b": b,
        "operation": op,
        "result": result
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/version")
def version():
    return {"version": "1.0.0"}

@app.get("/info")
def info():
    return {
        "name": "Simple Calculator API",
        "description": "A simple API to perform basic arithmetic operations",
        "author": "Your Name"
    }