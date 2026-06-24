import pickle
from fastapi import FastAPI, Request
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse
from typing import Annotated
import pandas as pd 
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

with open('placementpridictmodel.pkl','rb') as f:
    model=pickle.load(f)

app=FastAPI()

app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
templates = Jinja2Templates(directory=Path(__file__).parent)

class PredictionInput(BaseModel):
    cgpa:Annotated[float,Field(description='CGPA of collage',examples=[8.9])]
    iq:Annotated[int,Field(description='Intelligence Quotient',examples=[119])]
@app.post('/predict')
def prediction(input_data: PredictionInput) -> JSONResponse:
    datainfo=pd.DataFrame([{
        'cgpa':input_data.cgpa,
        'iq':input_data.iq
    }
    ]
    )
    predict=model.predict(datainfo)[0]
    return JSONResponse(status_code=200, content={'Placement': int(predict)})

@app.get("/")
async def read_root(request: Request):
    return templates.TemplateResponse(request, "frontend.html")