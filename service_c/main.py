from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/api/order/{user_id}")
def gateway(user_id: int):
    response = requests.get(f"http://service_b:8000/order/{user_id}")
    return response.json()
