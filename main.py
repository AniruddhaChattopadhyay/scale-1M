from fastapi import FastAPI
import asyncio
import time


app = FastAPI()

@app.get("/sync")
def hello_world_sync():
    time.sleep(0.01)
    return {"Hello": "World"}

@app.get("/async")
async def hello_world_async():
    await asyncio.sleep(0.01)
    return {"Hello": "World"}


