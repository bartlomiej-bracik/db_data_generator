from fastapi import FastAPI
import uvicorn
import json
from services import generator as gen
from pydantic import BaseModel

class GenInfo(BaseModel):
    db_name: str
    db_address: str | None = None
    db_port: str | None = None
    num_of_records: int
    include_name: bool
    include_email: bool
    include_address: bool
    include_phone_number:bool
    include_job: bool


app = FastAPI()





@app.post("/generate/")
async def create_item(gInfo: GenInfo):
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

