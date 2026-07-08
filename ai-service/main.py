from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "FreshMart AI Service Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
