from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Test App")

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Test Backend"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)