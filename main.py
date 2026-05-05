from fastapi import FastAPI
import models
from database import engine
from routes import router

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(debug=True) # debug=True helps show real errors in the browser
app.include_router(router)

@app.get("/")
def root():
    return {"message": "Welcome to the Task API"}
