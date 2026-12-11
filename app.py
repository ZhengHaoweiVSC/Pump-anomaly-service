from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from model import predict

app = FastAPI()

# Using reference_examples instead of AI guessing fields
# The shape of valid input. Anything else gets a 422 error.
# strict: no "51" as text. The limits are assumptions to confirm with Sam.
class Reading(BaseModel):
    sensor_id: str = Field(min_length=1)
    temperature_c: float = Field(ge=-40, le=200, strict=True)
    vibration_mm_s: float = Field(ge=0, le=100, strict=True)
    pressure_bar: float = Field(ge=0, le=50, strict=True)

# Without this, sending NaN can crash while building the error reply
@app.exception_handler(RequestValidationError)
def bad_input(request, exc):
    errors = [{"field": str(e["loc"][-1]), "problem": e["msg"]} for e in exc.errors()]
    return JSONResponse(status_code=422, content={"errors": errors})

# Health and predict I got from AI
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict_endpoint(reading: Reading):
    return predict(reading.model_dump())