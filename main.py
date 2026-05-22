from fastapi import FastAPI

app = FastAPI()

@app.get("/items")
def read_items(token: str):
    return {"token": token}