from fastapi import FastAPI
from pydantic import BaseModel

from backend.detector import analyse_email


app = FastAPI()


class EmailRequest(BaseModel):
    subject: str
    body: str
    sender: str = ""
    links: list[str] = []


@app.get("/")
def home():
    return {
        "message": "PhishGuard AI is running"
    }


@app.post("/analyse")
def analyse(request: EmailRequest):
    return analyse_email(
        subject=request.subject,
        body=request.body,
        sender=request.sender,
        links=request.links,
    )