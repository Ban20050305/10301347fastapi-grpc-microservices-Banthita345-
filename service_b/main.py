from fastapi import FastAPI, HTTPException
from grpc_client import get_user, get_cat

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "FastAPI is running alongside gRPC server!"}

@app.get("/user/{user_id}")
def get_user_info(user_id: int):
    try:
        user = get_user(user_id)
        return {
            "user_name": user.name,
            "email": user.email,
            "is_active": user.is_active
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail="User not found")

@app.get("/cats/{cat_id}")
def get_cat_info(cat_id: int):
    try:
        cat = get_cat(cat_id)
        return {
            "id": cat.id,
            "name": cat.name,
            "origin": cat.origin,
            "temperament": cat.temperament
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail="Cat not found")
