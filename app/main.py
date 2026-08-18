from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import json
from services import generator as gen
from pydantic import BaseModel
from others import GenInfo
from services import dbConnector as dbCon

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8010"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.post("/generate/")
async def create_item(gInfo: GenInfo):
    #return dbCon.connection(gInfo)
    return gInfo


@app.get("/")
def home():
    generatedName = gen.generatorOfName(5)
    #return {"message": "Test" }
    return json.dumps([{"name": name} for name in generatedName])


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
    )

