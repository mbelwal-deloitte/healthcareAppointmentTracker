from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api.deps import get_db, get_current_user_id
from app.schemas.appointment import AppointmentCreate, AppointmentUpdate, AppointmentRead
from app.services.appointments import create_appointment, reschedule_appointment, cancel_appointment
from app.models.appointment import Appointment

router = APIRouter(prefix="/appointments", tags=["appointments"])


@router.post("/", response_model=AppointmentRead)
def create_appointment_endpoint(payload: AppointmentCreate, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    patient_id = payload.patient_id or user_id
    if patient_id != user_id:
        raise HTTPException(status_code=403, detail="Cannot create appointment for another user")
    return create_appointment(db, patient_id=patient_id, provider_id=payload.provider_id, start_at=payload.start_at, end_at=payload.end_at, notes=payload.notes)


@router.patch("/{appt_id}", response_model=AppointmentRead)
def reschedule_appointment_endpoint(appt_id: int, payload: AppointmentUpdate, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    appt = db.get(Appointment, appt_id)
    if appt is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    if appt.patient_id != user_id:
        raise HTTPException(status_code=403, detail="Not allowed")
    if payload.start_at and payload.end_at:
        return reschedule_appointment(db, appt_id=appt_id, start_at=payload.start_at, end_at=payload.end_at, reason=payload.reschedule_reason)
    if payload.status == "cancelled":
        return cancel_appointment(db, appt_id=appt_id)
    raise HTTPException(status_code=400, detail="Invalid update request")


@router.get("/", response_model=List[AppointmentRead])
def list_my_appointments(db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    return db.query(Appointment).filter(Appointment.patient_id == user_id).all()
