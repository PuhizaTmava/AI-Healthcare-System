from typing import Optional
import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.doctor import Doctor
from app.models.user import User
from app.schemas.doctor_schema import DoctorCreate
from app.services.dependencies import require_admin
from app.services.cache_service import redis_client

router = APIRouter(
    prefix="/doctors",
    tags=["Doctors"]
)


@router.post("/")
def create_doctor(
    doctor: DoctorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    new_doctor = Doctor(**doctor.model_dump())

    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)

    return new_doctor


@router.get("/")
def get_doctors(
    specialization: Optional[str] = None,
    min_rating: Optional[float] = None,
    tenant_id: Optional[int] = None,
    db: Session = Depends(get_db)
):

    cache_key = f"doctors:{specialization}:{min_rating}"

    try:
        cached_data = redis_client.get(cache_key)

        if cached_data:
            return json.loads(cached_data)

    except Exception:
        cached_data = None

    query = db.query(Doctor)

    if specialization:
        query = query.filter(
            Doctor.specialization.ilike(f"%{specialization}%")
        )

    if min_rating:
        query = query.filter(
            Doctor.rating >= min_rating
        )

    if tenant_id:
    query = query.filter(Doctor.tenant_id == tenant_id)

    doctors = query.all()

    result = [
        {
            "id": doctor.id,
            "full_name": doctor.full_name,
            "specialization": doctor.specialization,
            "phone": doctor.phone,
            "rating": doctor.rating
        }
        for doctor in doctors
    ]

    try:
        redis_client.setex(
            cache_key,
            60,
            json.dumps(result)
        )

    except Exception:
        pass

    return result


@router.get("/{doctor_id}")
def get_doctor_by_id(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    return doctor


@router.delete("/{doctor_id}")
def delete_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    db.delete(doctor)
    db.commit()

    return {"message": "Doctor deleted successfully"}


@router.patch("/{doctor_id}")
def update_doctor(
    doctor_id: int,
    updated_doctor: DoctorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    doctor.full_name = updated_doctor.full_name
    doctor.specialization = updated_doctor.specialization
    doctor.phone = updated_doctor.phone
    doctor.rating = updated_doctor.rating

    db.commit()
    db.refresh(doctor)

    return doctor