from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import time
from fastapi import Request

from app.database.db import Base, engine
from app.database.db import Base
from app.routers import auth
from app.models import doctor
from app.routers import doctors
from app.models import appointment
from app.routers import appointments
from app.routers import ai
from app.routers import users
from app.models import department
from app.models import medical_record
from app.models import prescription
from app.models import payment
from app.models import notification
from app.models import review
from app.models import room
from app.models import schedule
from app.models import invoice
from app.models import insurance
from app.models import laboratory_test
from app.models import medicine
from app.models import emergency_contact
from app.models import hospital
from app.models import chat_message
from app.models import ai_analysis
from app.models import audit_log
from app.models import tenant

app = FastAPI(title="AI Healthcare System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    start_time = time.time()

    response = await call_next(request)

    process_time = time.time() - start_time

    print(
        f"{request.method} {request.url.path} "
        f"completed in {process_time:.4f}s "
        f"with status {response.status_code}"
    )

    return response

app.include_router(auth.router)
app.include_router(doctors.router)
app.include_router(appointments.router)
app.include_router(ai.router)
app.include_router(users.router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "AI Healthcare Backend is running"}