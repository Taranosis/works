from fastapi import FastAPI, Body, Query
from fastapi.responses import JSONResponse
import random
import psutil

app = FastAPI()

@app.get("/api/status")
def get_status():
    return JSONResponse(content={"status": "API работает"})

@app.get("/api/pc")
def get_pc():
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    return JSONResponse(content={
        "cpu_percent": psutil.cpu_percent(interval=1),
        "ram_percent": memory.percent,
        "ram_used_gb": round(memory.used / (1024**3), 2),
        "ram_total_gb": round(memory.total / (1024**3), 2),
        "disk_percent": disk.percent,
        "disk_used_gb": round(disk.used / (1024**3), 2),
        "disk_total_gb": round(disk.total / (1024**3), 2)
    })

@app.get("/api/random-number")
def get_random_number():
    return JSONResponse(content={"random_number": random.randint(1, 10000)})

@app.get("/api/sayhello")
def get_sayhello(name: str = Query(..., description="Имя пользователя")):
    return JSONResponse(content={"message": f"Привет, {name}!"})

@app.post("/api/sayhello")
def post_sayhello(name: str = Body(..., embed=True)):
    return JSONResponse(content={"message": f"Привет, {name}!"})