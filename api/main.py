"""Osprey API — government hold-line automation and form assistance."""
from fastapi import FastAPI
from api.transcription import router as transcription_router
from api.webhooks.twilio import router as twilio_router

app = FastAPI(title="Osprey", version="0.1.0")

app.include_router(twilio_router)
app.include_router(transcription_router)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "osprey"}
