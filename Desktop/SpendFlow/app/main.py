from fastapi import FastAPI

app = FastAPI(
    title="SpendFlow API",
    description="Backend API for SpendFlow expense tracker  ",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to the SpendFlow API"
    }