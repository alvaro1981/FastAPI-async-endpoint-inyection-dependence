# main.py
from fastapi import FastAPI
import time
import asyncio

app = FastAPI()

@app.get("/sync-task/")
def sync_task():
    time.sleep(5)  # silulates a blocking task
    return {"message":"Sync task completed"}

@app.get("/async-task/")
async def async_task():
    await asyncio.sleep(5) # Non-blocking, async task
    return {"message":"Async task completed"}
