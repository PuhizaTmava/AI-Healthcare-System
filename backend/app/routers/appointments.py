from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import HTTPException
from fastapi import BackgroundTasks
import time

from app.database.db import get_db
from app.models.appointment import Appointment
from app.schemas.appointment_schema import AppointmentCreate


router = APIRouter(
    prefix="/appointments",
    tags=["Appointments"]
)

def send_appointment_email(email: str):
    time.sleep(3)

    print(f"Email sent to {email}")

@router.post("/")
def create_appointment(
    appointment: AppointmentCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    new_appointment = Appointment(**appointment.model_dump())

    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)

    background_tasks.add_task(
        send_appointment_email,
        "patient@gmail.com"
    )

    return {
        "message": "Appointment created successfully",
        "appointment": new_appointment
    }


@router.get("/")
def get_appointments(db: Session = Depends(get_db)):
    return db.query(Appointment).all()


@router.get("/patient/{patient_id}")
def get_patient_appointments(patient_id: int, db: Session = Depends(get_db)):
    return db.query(Appointment).filter(Appointment.patient_id == patient_id).all()


@router.patch("/{appointment_id}/status")
def update_appointment_status(
    appointment_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()

    if not appointment:
        return {"message": "Appointment not found"}

    appointment.status = status
    db.commit()
    db.refresh(appointment)

    return appointment


@router.get("/{appointment_id}")
def get_appointment_by_id(appointment_id: int, db: Session = Depends(get_db)):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()

    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    return appointment


@router.get("/doctor/{doctor_id}")
def get_doctor_appointments(doctor_id: int, db: Session = Depends(get_db)):
    return db.query(Appointment).filter(Appointment.doctor_id == doctor_id).all()


@router.delete("/{appointment_id}")
def delete_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()

    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    db.delete(appointment)
    db.commit()

    return {"message": "Appointment deleted successfully"}