from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

app = FastAPI()

# Load model
with open("model/model.pkl", "rb") as f:
    model = pickle.load(f)

# Input schema (JSON body)
class HouseInput(BaseModel):
    area: float

@app.get("/")
def home():
    return {"message": "ML API is running"}

@app.post("/predict")
def predict(data: HouseInput):
    area = data.area
    prediction = model.predict(np.array([[area]]))
    return {"predicted_price": prediction[0]}
