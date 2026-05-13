from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Main page"}

@app.get("/health")
async def health():
    return {"status": "Health tab"}

@app.get("/status")
async def status():
    return {"status": "Status tab"}