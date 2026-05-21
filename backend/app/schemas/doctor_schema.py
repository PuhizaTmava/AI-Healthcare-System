from pydantic import BaseModel


class DoctorCreate(BaseModel):
    full_name: str
    specialization: str
    phone: str | None = None
    rating: float = 0.0