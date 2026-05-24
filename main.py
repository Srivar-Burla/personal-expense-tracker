from fastapi import FastAPI
app = FastAPI()

from database import engine, Base
import models

Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"message":"Personal Finance Tracker API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
    
