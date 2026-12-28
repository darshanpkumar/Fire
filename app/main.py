from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

# class predictReq(BaseModel):
#     dist_km : float = Field(gt=0)
#     items :int = Field(ge=1 ,le=50)

# @app.post("/predict",response_model=predictRes)
# def predict(data: predictReq):
#     eta = data.dist_km *4 + data.items*2
#     return {"etaMin":eta }

class predictReq(BaseModel):
    num1 : float = Field
    num2 :int = Field(gt=0,le=20)

class predictRes(BaseModel):
    ans:float

@app.post("/div",response_model=predictRes)
def div(data: predictReq):
    answer = data.num1/data.num2
    return {"ans":answer}