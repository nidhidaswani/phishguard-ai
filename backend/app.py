from fastapi import FastAPI
from pydantic import BaseModel

from backend.detector import analyse_email
from backend.ml_detector import analyse_email_with_ml
from backend.hybrid_detector import analyse_email_hybrid

from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)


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

@app.post("/analyse-ml")
def analyse_ml(request: EmailRequest):
    return analyse_email_with_ml(
        subject=request.subject,
        body=request.body,
    )

@app.post("/analyse-hybrid")
def analyse_hybrid(request: EmailRequest):
    return analyse_email_hybrid(
        subject=request.subject,
        body=request.body,
        sender=request.sender,
        links=request.links,
    )
