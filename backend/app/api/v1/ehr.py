from fastapi import APIRouter, Depends
from app.core.config import settings

router = APIRouter(prefix="/ehr", tags=["ehr"])


@router.get("/patient/{patient_id}/summary")
def get_patient_summary(patient_id: int):
    # Stubbed endpoint for EHR integration
    # In production, call EHR via FHIR APIs using settings.ehr_base_url and API keys
    return {"patient_id": patient_id, "allergies": [], "medications": [], "conditions": []}
