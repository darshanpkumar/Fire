from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class PredictRequest (BaseModel):
    num1 : float
    num2 :int = Field(gt=0,le=20)

class PredictResponse(BaseModel):
    ans:float

@app.post("/div",response_model=PredictResponse)
def div(data: PredictRequest ):
    answer = data.num1/data.num2
    return {"ans":answer}