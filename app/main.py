import os
from dotenv import load_dotenv

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from supabase import create_client, Client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

app = FastAPI()

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class LeadResult(BaseModel):
    sender_name: str
    company_name: str
    original_message: str
    score: int
    category: str
    analysis: str
    is_spam: bool

@app.post("/callback")
async def write_lead_to_supabase(lead: LeadResult):
    try:
        response = supabase.table("leads").insert(lead.model_dump()).execute()
        return {"message": "Saved to Supabase", "data": response.data}
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok"}