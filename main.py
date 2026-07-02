from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Create FastAPI app
app = FastAPI()

# Load trained model
model = joblib.load("multiple_linear_regression_model.pkl")


# Input data structure
class StartupData(BaseModel):
    rd_spend: float
    administration: float
    marketing_spend: float
    state: str


@app.get("/")
def home():
    return {"message": "Startup Profit Prediction API"}


@app.post("/predict")
def predict(data: StartupData):

    # One-Hot Encoding (same as training)
    state_florida = 1 if data.state == "Florida" else 0
    state_new_york = 1 if data.state == "New York" else 0

    input_data = np.array([[
        data.rd_spend,
        data.administration,
        data.marketing_spend,
        state_florida,
        state_new_york
    ]])

    prediction = model.predict(input_data)

    return {
        "Predicted Profit": float(prediction[0])
    }