from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field
import logging

app = FastAPI()

logging.basicConfig(level = logging.INFO)
logger = logging.getLogger(__name__)


class PredictRequest (BaseModel):
    num1 : float
    num2 :int = Field(gt=0,le=20)

class PredictResponse(BaseModel):
    ans:float

# @app.post("/div",response_model=PredictResponse)
# def div(data: PredictRequest ):
#     answer = data.num1/data.num2
#     return {"ans":answer}

@app.post("/div")
def div(req: PredictRequest):
    logger.info("Divide request: %s/%s",req.num1,req.num2)
    if req.num1 == 0:
        logger.warning("num1 is zero")
        raise HTTPException(status_code=400,detail="num1 cannot be zero")
    return {"ans":req.num1/req.num2}