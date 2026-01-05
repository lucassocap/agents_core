from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="The Cicuma Engine: An abstraction layer for deterministic autonomous cells.",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "system": "Cicuma Engine (Active)",
        "status": "operational",
        "version": settings.VERSION,
        "environment": settings.ENVIRONMENT
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/webhook/hubspot")
async def hubspot_webhook(request: Request):
    """
    The Cortex Input: Receives signals from HubSpot (Downstream Netora applications).
    Routes signals to the appropriate Cell (Optimizer/Liquidator) based on Deal Tags.
    """
    try:
        payload = await request.json()
        print(f"Received Signal: {payload}")
        # TODO: Dispatch to Pub/Sub or invoke Cell directly
        return {"status": "signal_received", "payload_size": len(str(payload))}
    except Exception as e:
        print(f"Error processing signal: {e}")
        raise HTTPException(status_code=500, detail="Signal processing failed")

@app.post("/fire-alarm/analyze")
async def fire_alarm_analyze(request: Request):
    """
    Invokes the CellFireAlarm to analyze building parameters.
    """
    try:
        from app.agents.fire_alarm.cell import CellFireAlarm
        payload = await request.json()
        
        cell = CellFireAlarm()
        result = await cell.run_safely(payload)
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
