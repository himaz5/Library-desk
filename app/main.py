from fastapi import FastAPI

app= FastAPI(title="Library-desk",version = "1.0.0")

@app.get("/health")
def health():
    return {"status": "okay" }


