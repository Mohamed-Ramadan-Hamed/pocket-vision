from fastapi import FastAPI
from routes import base
from routes import vision

app = FastAPI()

app.include_router(base.base_router)
app.include_router(vision.vision_router)
