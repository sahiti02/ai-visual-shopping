from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok", "msg": "FastAPI + Python 3.11 ready"}
