from fastapi import FastAPI

app = FastAPI(title="Art Europe Bot")

@app.get("/")
async def root():
    return {"message": "Art Europe API"}

@app.get("/health")
async def health():
    return {"status": "healthy"}