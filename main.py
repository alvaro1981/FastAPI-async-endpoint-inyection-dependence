# main.py
from fastapi import FastAPI, Depends, Request
import time
import asyncio
import httpx

app = FastAPI()

@app.get("/sync-task/")
def sync_task():
    time.sleep(5)  # silulates a blocking task
    return {"message":"Sync task completed"}

@app.get("/async-task/")
async def async_task():
    await asyncio.sleep(5) # Non-blocking, async task
    return {"message":"Async task completed"}

@app.post("/webhook")
async def webhook(request: Request):
    payload = await request.json()

    print("Headers:", request.headers)
    print("Body:", payload)

    return {"status":"ok"}

async def log_request(request: Request):
    print(f"Request path: {request.url.path}")
    return {"path": request.url.path}


@app.get("/log/", dependencies=[Depends(log_request)])
async def log_route():
    return {"message": "Logging each request"}

async def fetch_data():
    async with httpx.AsyncClient() as client:
        response = await client.get("https://jsonplaceholder.typicode.com/posts/1")
    return response.json()

@app.get("/external-data/")
async def get_external_data(data: dict = Depends(fetch_data)):
    return {"external_data": data}


