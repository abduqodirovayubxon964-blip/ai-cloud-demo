from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "status": "Ishlayapti!",
        "xabar": "GitHub'dan olinib Cloud'ga muvaffaqiyatli o'rnatildi."
    }
