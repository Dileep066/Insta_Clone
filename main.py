from fastapi import FastAPI
from routers import posts

app = FastAPI(title="InstaClone API")

app.include_router(posts.router)

@app.get("/")
def root():
    return {"message": "Welcome to InstaClone API"}
