from fastapi import FastAPI
from pydantic import BaseModel
from valuer import value_estimator

app = FastAPI()

class ApartmentInfo(BaseModel):
    surface: float
    n_rooms: int

@app.get("/")
def home():
    return {"message": "Apartment Value Estimator API"}


@app.post("/valuer/")
def est_price(data: ApartmentInfo):
    estimated_price = value_estimator(data.surface, data.n_rooms)
    return {
        "estimated_price": estimated_price,
        "features": {
            "surface": data.surface,
            "n_rooms": data.n_rooms
        }
    }