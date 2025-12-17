from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import app.api.router.webhook as webhook_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(webhook_router.router)

@app.get("/")
def root():
    return {"message": "Hello, World!"}