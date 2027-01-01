from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from decoder.decoder import decode
from pydantic import BaseModel
from typing import Literal
from .database import get_db
from sqlalchemy.orm import Session
from .authenticator import require_user

app = FastAPI()

origins = [
    "http://localhost:5173",
    "https://dna-decoding-full-stack.vercel.app",
    "https://decodedna.tech",
    "https://www.decodedna.tech",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class DecodeRequest(BaseModel):
    """Payload accepted by the DNA decoding endpoint."""

    strand: str
    strand_type: Literal["mrna", "coding", "template"]
    five_to_three: bool


@app.post("/decode")
def decode_dna(request: DecodeRequest, db: Session = Depends(get_db)):
    """Decode a strand and return its converted codons and proteins."""
    try:
        converted, proteins = decode(request.strand, request.strand_type, request.five_to_three)
        return {"converted": converted, "proteins": proteins}
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))\


@app.get("/private-route")
def private_route(user=Depends(require_user)):
    return {"user_id": user["sub"]}
