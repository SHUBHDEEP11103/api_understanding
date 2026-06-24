from fastapi import FastAPI, Response
from pydantic import BaseModel
from typing import List 


# app = FastAPI(root_path = '/chai/home')
app = FastAPI()

class Tea(BaseModel):
    id:int
    name:str
    origin:str

teas: List[Tea] = []


@app.get('/')
async def root():
    return {'message':'hey, there',}

@app.get('/teas')
async def get_teas():
    return teas


@app.put('/teas/{id}')
async def rename_teas(id:int, new_tea: Tea):
    for ind, t in enumerate(teas):
        if(t.id == id):
            teas[ind] = new_tea
            return teas[ind]
    return {'error':'Tea not found'}


@app.post('/teas')
async def add_teas(tea: Tea):
    teas.append(tea)
    return tea

@app.delete('/teas/{id}')
async def delete_teas(id:int, new_tea: Tea):
    for ind, t in enumerate(teas):
        if(t.id == id):
            teas.pop(ind)
            return Response(status_code=204)
            
    return {'error':'Tea not found'}