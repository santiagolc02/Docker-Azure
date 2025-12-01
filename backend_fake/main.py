from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI(title="Fake Azure ML Endpoint")

class Passenger(BaseModel):
    Pclass: int
    Sex: str
    Age: float
    SibSp: int
    Parch: int
    Fare: float

class InputData(BaseModel):
    data: list[Passenger]

@app.post("/score")
async def score(input_data: InputData):
    # Simulación de predicción
    prediction = random.choice([0, 1])

    # Respuesta simulada como si fuera Azure
    return {
        "result": prediction,
        "model": "Fake Titanic Model",
        "status": "success"
    }
